import json
from typing import Any, Callable
from functools import wraps

# ========================================
# 定义数据类型
Data = dict[str, Any]
ExportFn = Callable[[Data], None]
# ========================================


# ========================================
# 使用装饰器实现注册器
exporters: dict[str, ExportFn] = {}


def register_exporter(format: str) -> Callable[[ExportFn], ExportFn]:
    def decorator(fn: ExportFn) -> ExportFn:
        @wraps(fn)
        def wrapper(data: Data) -> None:
            return fn(data)

        exporters[format] = wrapper
        return wrapper

    return decorator


# ========================================


@register_exporter("pdf")
def export_pdf(data: Data) -> None:
    print(f"Exporting data to PDF: {data}")


@register_exporter("csv")
def export_csv(data: Data) -> None:
    print(f"Exporting data to CSV: {data}")


@register_exporter("json")
def export_json(data: Data) -> None:
    print("Exporting data to JSON")
    print(json.dumps(data, indent=2))


@register_exporter("xml")
def export_xml(data: Data) -> None:
    print("Exporting data to XML")


def export_data(data: Data, format: str) -> None:
    exporter = exporters.get(format)
    if exporter is None:
        raise ValueError(f"No exporter found for format: {format}")
    exporter(data)


def main() -> None:
    sample_data: Data = {"name": "ymk", "age": 27}
    export_data(sample_data, "xml")


if __name__ == "__main__":
    main()
