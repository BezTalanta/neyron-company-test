from logging import FileHandler, Formatter, getLogger

global_logger = getLogger()

handler = FileHandler(filename="log.log")

formatter = Formatter(fmt="%(asctime)s,%(msecs)d: %(route)s: %(functionName)s: %(levelname)s: %(message)s")

handler.setFormatter(formatter)

global_logger.addHandler(handler)
global_logger.setLevel("DEBUG")
