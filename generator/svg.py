from xml.sax.saxutils import escape, quoteattr


def _format(value):
    if isinstance(value, float):
        value = round(value, 2)
        return str(int(value)) if value.is_integer() else str(value)
    return str(value)


def _attributes(attrs):
    return "".join(
        f" {name.rstrip('_').replace('_', '-')}={quoteattr(_format(value))}"
        for name, value in attrs.items()
        if value is not None
    )


def el(tag, *children, **attrs):
    inner = "".join(children)
    opening = f"<{tag}{_attributes(attrs)}"
    return f"{opening}>{inner}</{tag}>" if inner else f"{opening}/>"


def text(content, *, tag="text", **attrs):
    return el(tag, escape(content), **attrs)


def tspan(content, **attrs):
    return text(content, tag="tspan", **attrs)


def group(*children, **attrs):
    return el("g", *children, **attrs)
