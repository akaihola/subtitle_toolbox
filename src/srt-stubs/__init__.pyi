from collections.abc import Iterable
from datetime import timedelta

class Subtitle:
    index: int | None
    start: timedelta
    end: timedelta
    content: str
    proprietary: str
    def __init__(
        self,
        index: int | None,
        start: timedelta,
        end: timedelta,
        content: str,
        proprietary: str = ...,
    ) -> None: ...
    def to_srt(self, strict: bool = ..., eol: str | None = ...) -> str: ...

def make_legal_content(content: str) -> str: ...
def timedelta_to_srt_timestamp(timedelta_timestamp: timedelta) -> str: ...
def srt_timestamp_to_timedelta(timestamp: str) -> timedelta: ...
def sort_and_reindex(
    subtitles: Iterable[Subtitle],
    start_index: int = ...,
    in_place: bool = ...,
    skip: bool = ...,
) -> Iterable[Subtitle]: ...
def parse(srt: str, ignore_errors: bool = ...) -> Iterable[Subtitle]: ...
def compose(
    subtitles: Iterable[Subtitle],
    reindex: bool = ...,
    start_index: int = ...,
    strict: bool = ...,
    eol: str | None = ...,
    in_place: bool = ...,
) -> str: ...

class SRTParseError(Exception):
    expected_start: int
    actual_start: int
    unmatched_content: str
    def __init__(
        self, expected_start: int, actual_start: int, unmatched_content: str
    ) -> None: ...

class TimestampParseError(ValueError): ...
