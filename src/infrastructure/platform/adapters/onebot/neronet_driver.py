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
    3. 边界选择：按返回顺序取首条（NeroNet 按 sequence 升序），不按时间戳。
    """

    name: str = "neronet"

    def select_history_boundary(
        self,
        messages: list[dict[str, object]],
    ) -> dict[str, object]:
        """按序号顺序取本页最早的一条消息。

        NeroNet 的 history.before 按 sequence 升序返回；个别消息（被转发的旧图、
        补发的历史消息等）的 time 与 sequence 不一致。若按时间戳挑边界，这类
        旧消息会让分页误判“已到达起始时间”，在第一页就停止。

        Args:
            messages: 本批次原始消息（非空，且已按 sequence 升序）

        Returns:
            dict[str, object]: 序号最小的一条消息
        """
        return messages[0]
