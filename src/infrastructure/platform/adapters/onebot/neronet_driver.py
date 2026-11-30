"""
NeroNet 协议端适配驱动 (NeroNet Driver)

NeroNet 的 get_group_msg_history 只接受 message_id 作为回溯锚点：message_seq 会被
忽略，reverseOrder 也不生效；返回的历史消息里没有 message_seq / real_id 字段。
分页行为沿用 sl 驱动的 message_id 策略。
"""

from __future__ import annotations

from .sl_driver import SLDriver


class NeroNetDriver(SLDriver):
    """NeroNet 方言驱动。

    特性与行为：
    1. 历史消息拉取：仅传 group_id, count, message_id（NeroNet 忽略 message_seq）。
    2. 锚点提取：只用 message_id，避免把服务端未返回的字段当作下一页锚点。
    """

    name: str = "neronet"
