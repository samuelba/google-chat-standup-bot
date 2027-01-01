import logging

from bot.utils.Logger import logger, setup_logger


def test_debug_messages_are_only_logged_in_debug_mode():
    setup_logger(False, '')
    assert not logger.isEnabledFor(logging.DEBUG)
    assert logger.isEnabledFor(logging.INFO)

    setup_logger(True, '')
    assert logger.isEnabledFor(logging.DEBUG)
