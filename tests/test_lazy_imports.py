import importlib

from kreyolib import convert


def test_exported_function_survives_submodule_import():
    text_to_num_module = importlib.import_module("kreyolib.convert.text_to_num")
    text_to_num = text_to_num_module.text_to_num
    exported_text_to_num = importlib.import_module("kreyolib.convert").text_to_num

    assert convert.text_to_num is text_to_num
    assert exported_text_to_num is text_to_num
