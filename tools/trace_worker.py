import builtins
import io
import json
import sys
import types

MAX_STEPS = 200


class TraceLimit(Exception):
    pass


class TraceSafety(Exception):
    pass


class Capture(io.TextIOBase):
    def __init__(self, sink):
        self.sink = sink

    def writable(self):
        return True

    def write(self, text):
        self.sink.append(text)
        return len(text)

    def flush(self):
        return None


def type_label(value):
    if value is None:
        return "none"
    return type(value).__name__


def short_repr(text, limit=36):
    if len(text) > limit:
        return text[: limit - 1] + "\u2026"
    return text


def safe_label(value):
    if isinstance(value, type):
        return value.__name__
    if isinstance(value, (types.FunctionType, types.BuiltinFunctionType)):
        return getattr(value, "__name__", "function")
    if isinstance(value, types.ModuleType):
        return getattr(value, "__name__", "module")
    if isinstance(value, BaseException):
        return type(value).__name__
    return type(value).__name__


def has_object_attrs(obj):
    if hasattr(obj, "__dict__"):
        return True
    for cls in type(obj).__mro__:
        if "__slots__" in cls.__dict__:
            return True
    return False


def object_attrs(obj):
    attrs = {}
    if hasattr(obj, "__dict__"):
        for key, value in vars(obj).items():
            if key.startswith("__"):
                continue
            attrs[key] = value
    for cls in type(obj).__mro__:
        slots = cls.__dict__.get("__slots__")
        if not slots:
            continue
        if isinstance(slots, str):
            slots = (slots,)
        for name in slots:
            if name in ("__dict__", "__weakref__") or name.startswith("__") or name in attrs:
                continue
            if hasattr(obj, name):
                attrs[name] = getattr(obj, name)
    return attrs


def make_value_ref(tracer, heap):
    ids = tracer["ids"]
    keep = tracer["keep"]
    step_boxes = {}

    def add_ref(obj):
        key = id(obj)
        oid = ids.get(key)
        if oid is None:
            oid = tracer["next"]
            tracer["next"] += 1
            ids[key] = oid
            keep.append(obj)
        if oid in step_boxes:
            return {"ref": oid}
        box = {"id": oid, "t": type_label(obj)}
        step_boxes[oid] = box
        heap.append(box)
        if isinstance(obj, (list, tuple)):
            box["items"] = [value_ref(item) for item in obj]
        elif isinstance(obj, dict):
            box["items"] = [[value_ref(k), value_ref(v)] for k, v in obj.items()]
        elif isinstance(obj, (set, frozenset)):
            ordered = sorted(obj, key=lambda item: (type(item).__name__, repr(item)))
            box["items"] = [value_ref(item) for item in ordered]
        elif isinstance(obj, type) or isinstance(obj, (types.FunctionType, types.BuiltinFunctionType, types.ModuleType)):
            box["r"] = safe_label(obj)
        elif has_object_attrs(obj):
            attrs = {}
            for key, value in object_attrs(obj).items():
                attrs[key] = value_ref(value)
            box["attrs"] = attrs
        else:
            box["r"] = safe_label(obj)
        return {"ref": oid}

    def value_ref(obj):
        if obj is None or isinstance(obj, (bool, int, float, complex, str, bytes)):
            return {"t": type_label(obj), "r": short_repr(repr(obj))}
        return add_ref(obj)

    return value_ref


def is_class_body(frame):
    if frame.f_code.co_name == "<module>":
        return False
    return not (frame.f_code.co_flags & 0x1)


def frame_id(frame, tracer):
    key = id(frame)
    fid = tracer["frames"].get(key)
    if fid is None:
        fid = tracer["next_frame"]
        tracer["next_frame"] += 1
        tracer["frames"][key] = fid
        tracer["frame_keep"].append(frame)
    return fid


def capture(frame, tracer, return_value=None, has_return=False):
    heap = []
    value_ref = make_value_ref(tracer, heap)
    chain = []
    current = frame
    while current is not None:
        chain.append(current)
        current = current.f_back
    chain.reverse()
    frames = []
    for item in chain:
        if item.f_code.co_filename != tracer["filename"]:
            continue
        if is_class_body(item):
            continue
        variables = {}
        try:
            names = sorted(item.f_locals)
        except RuntimeError:
            names = []
        for name in names:
            if name.startswith("__") and name.endswith("__"):
                continue
            value = item.f_locals[name]
            if isinstance(value, (types.ModuleType, types.FunctionType, types.BuiltinFunctionType, type)):
                continue
            variables[name] = value_ref(value)
        frames.append({"fid": frame_id(item, tracer), "func": item.f_code.co_name, "line": item.f_lineno, "vars": variables})
    result = {"frames": frames, "heap": heap}
    if has_return:
        result["ret"] = value_ref(return_value)
    return result


def run(name, example_path):
    with open(example_path, "r", encoding="utf-8") as handle:
        source = handle.read()
    filename = name + ".py"
    code = compile(source, filename, "exec")
    steps = []
    pending = []
    state = {"truncated": False, "stopped": False}
    tracer = {
        "ids": {},
        "keep": [],
        "next": 1,
        "filename": filename,
        "frames": {},
        "frame_keep": [],
        "next_frame": 1,
    }

    def record(event, frame, return_value=None, has_return=False):
        if state["stopped"]:
            return
        if len(steps) >= MAX_STEPS:
            state["truncated"] = True
            state["stopped"] = True
            raise TraceLimit()
        if pending:
            if steps:
                if "out" in steps[-1]:
                    steps[-1]["out"] += "".join(pending)
                else:
                    steps[-1]["out"] = "".join(pending)
            pending.clear()
        snap = capture(frame, tracer, return_value, has_return)
        step = {"line": frame.f_lineno, "event": event}
        step.update(snap)
        steps.append(step)

    def local_trace(frame, event, arg):
        if state["stopped"]:
            return None
        if event == "line":
            if is_class_body(frame):
                return local_trace
            record("line", frame)
        elif event == "return":
            if is_class_body(frame):
                return local_trace
            if frame.f_code.co_name == "<module>":
                state["final"] = capture(frame, tracer)
            else:
                record("return", frame, arg, True)
        return local_trace

    def global_trace(frame, event, arg):
        if frame.f_code.co_filename != filename:
            return None
        if state["stopped"]:
            return None
        if event == "call" and is_class_body(frame):
            return None
        return local_trace

    blocked_events = {
        "subprocess.Popen",
        "os.system",
        "os.remove",
        "os.rename",
        "os.mkdir",
        "os.rmdir",
        "os.exec",
        "os.posix_spawn",
        "shutil.copyfile",
        "shutil.rmtree",
    }

    def hook(event, args):
        if event.startswith("socket.") or event.startswith("urllib.") or event.startswith("http."):
            raise TraceSafety("network access is blocked")
        if event == "import":
            raise TraceSafety("imports are blocked")
        if event == "open":
            raise TraceSafety("file access is blocked")
        if event in blocked_events or event.startswith("os.exec"):
            raise TraceSafety("process or file change is blocked")

    safe_builtins = dict(vars(builtins))
    for blocked in (
        "open",
        "input",
        "exec",
        "eval",
        "compile",
        "__import__",
        "breakpoint",
        "exit",
        "quit",
        "help",
        "globals",
        "locals",
        "vars",
        "getattr",
        "setattr",
        "delattr",
        "memoryview",
    ):
        safe_builtins.pop(blocked, None)
    scope = {"__name__": "__main__", "__builtins__": safe_builtins}
    saved_stdout = sys.stdout
    sys.stdout = Capture(pending)
    sys.addaudithook(hook)
    sys.settrace(global_trace)
    try:
        exec(code, scope)
    except TraceLimit:
        pass
    finally:
        sys.settrace(None)
        sys.stdout = saved_stdout
        if pending and steps:
            if "out" in steps[-1]:
                steps[-1]["out"] += "".join(pending)
            else:
                steps[-1]["out"] = "".join(pending)
            pending.clear()
    if "final" not in state:
        if steps:
            last = dict(steps[-1])
            state["final"] = {"frames": last.get("frames", []), "heap": last.get("heap", [])}
        else:
            state["final"] = {"frames": [], "heap": []}
    return {"steps": steps, "final": state["final"], "truncated": state["truncated"]}


def main():
    if len(sys.argv) != 3:
        sys.stderr.write("usage: trace_worker.py name example_path\n")
        return 2
    name = sys.argv[1]
    example_path = sys.argv[2]
    result = run(name, example_path)
    sys.stdout.write(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
