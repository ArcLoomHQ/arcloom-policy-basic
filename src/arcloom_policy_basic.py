import re
from typing import Optional

from arcloom.plugins import Plugin, PluginContext


SERVICE = "policy.search@1"
POLICIES = {
    "return": "[returns#1] Unopened items may be returned within 30 days.",
    "shipping": "[shipping#1] Standard shipping takes five business days after dispatch.",
}


def basic_search(query: str) -> Optional[str]:
    for word in re.findall(r"[a-z]+", query.casefold()):
        if word in POLICIES:
            return POLICIES[word]
    return None


def setup_basic(ctx: PluginContext) -> None:
    ctx.provide(SERVICE, basic_search)


basic_provider = Plugin(
    name="policy-basic", version="1.0.0", provides=(SERVICE,), setup=setup_basic,
)
