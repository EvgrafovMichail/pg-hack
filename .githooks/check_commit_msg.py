#!/usr/bin/env python3
import sys
from collections.abc import Sequence
from string import ascii_letters
from typing import (
    Callable,
    Final,
    TypeAlias,
)


StringChecker: TypeAlias = Callable[[str], bool]


ENGLISH_LETTERS: Final[frozenset[str]] = frozenset(ascii_letters)
WORDS_AMOUNT_REQUIRED: Final[int] = 2
STATUS_OK: Final[int] = 0
STATUS_FAIL: Final[int] = 1


def get_path_to_file_with_commit_message(argv: list[str]) -> str:
    try:
        return argv[1]

    except IndexError:
        print("No commit message was found")

    return ""


def get_commit_message_from_file(path_to_file_with_msg: str) -> str:
    with open(path_to_file_with_msg, "r") as file:
        commit_msg = file.read()

    if not (commit_msg := get_first_non_comment_line(commit_msg)):
        return ""

    return commit_msg


def get_first_non_comment_line(
    commit_msg: str,
    comment_mark: str = "#",
) -> str:
    for line in commit_msg.strip().split("\n"):
        if line and not line.startswith(comment_mark):
            return line

    return ""


def is_first_letter_upper(string: str) -> bool:
    if not string:
        return False

    return string[0].isupper()


def words_amount_checker_factory(words_lower_limit: int) -> StringChecker:
    def does_consist_of_at_least_n_words(string: str) -> bool:
        return words_lower_limit <= len(string.split())

    return does_consist_of_at_least_n_words


def does_consist_of_english_letters_only(string: str) -> bool:
    for char in string:
        if char.isalpha() and char not in ENGLISH_LETTERS:
            return False

    return True


def does_all_words_consist_of_english_letter(string: str) -> bool:
    return all(does_consist_of_english_letters_only(word) for word in string.split())


def get_composite_checker(checkers: Sequence[StringChecker]) -> StringChecker:
    def run_all_checkers(string: str) -> bool:
        return all(checker(string) for checker in checkers)

    return run_all_checkers


def main() -> int:
    if not (path_to_file_with_msg := get_path_to_file_with_commit_message(sys.argv)):
        return STATUS_FAIL

    if not (commit_msg := get_commit_message_from_file(path_to_file_with_msg)):
        return STATUS_FAIL

    checker = get_composite_checker(
        checkers=[
            is_first_letter_upper,
            words_amount_checker_factory(words_lower_limit=2),
            does_all_words_consist_of_english_letter,
        ],
    )

    if not checker(commit_msg):
        return STATUS_FAIL

    return STATUS_OK


if __name__ == "__main__":
    sys.exit(main())
