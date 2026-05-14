from identificar_sistema import identificar_so
import os

def test_identificar_windows(monkeypatch):

    monkeypatch.setattr(os, "name", "nt")

    assert identificar_so() == "Windows"


def test_identificar_linux(monkeypatch):

    monkeypatch.setattr(os, "name", "posix")

    assert identificar_so() == "Linux/Unix"


def test_identificar_outro(monkeypatch):

    monkeypatch.setattr(os, "name", "java")

    assert identificar_so() == "Outro sistema"

    

