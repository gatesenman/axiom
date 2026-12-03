"""Shared validation for LLM endpoint and proxy URLs."""

from __future__ import annotations

from urllib.parse import urlparse

from axiom.errors import AxiomError


def clean_http_url(value: str, *, limit: int = 300) -> str:
    text = (value or "").strip()
    if not text:
        return ""
    parsed = urlparse(text)
    if parsed.scheme not in {"http", "https"}:
        raise AxiomError(
            "接口地址需要以 http:// 或 https:// 开头。",
            "The base URL must start with http:// or https://.",
        )
    if not parsed.hostname:
        raise AxiomError("接口地址格式不正确。", "The base URL is not a valid HTTP URL.")
    if parsed.username or parsed.password:
        raise AxiomError("接口地址不能包含用户名或密码。", "The base URL must not include credentials.")
    return text[:limit]


def clean_proxy_url(value: str, *, limit: int = 300) -> str:
    text = (value or "").strip()
    if not text:
        return ""
    parsed = urlparse(text)
    if parsed.scheme not in {"http", "https", "socks5", "socks5h", "socks"}:
        raise AxiomError(
            "代理地址需要以 http://、https:// 或 socks5:// 开头。",
            "A proxy URL must start with http://, https://, or socks5://.",
        )
    if not parsed.hostname:
        raise AxiomError("代理地址格式不正确。", "The proxy URL is not valid.")
    return text[:limit]
