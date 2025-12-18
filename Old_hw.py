import types
from Use_decorators import logger

@logger
def flat_generator(list_of_lists):
    main_cursor = 0
    while main_cursor < len(list_of_lists):
        inner_cursor = 0

        while inner_cursor < len(list_of_lists[main_cursor]):
            yield list_of_lists[main_cursor][inner_cursor]
            inner_cursor += 1
        main_cursor += 1
