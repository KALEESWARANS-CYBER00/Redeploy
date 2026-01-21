import pytest
import os
from redeploy.core.config import load_config, save_config

def test_config_initialization():
    cfg = load_config()
    assert isinstance(cfg, dict)
    assert "deployments" in cfg

def test_deployment_logic():
    # Simple mock check
    from redeploy.core.setup import _save_deployment
    # Use a mock path that exists
    path = os.getcwd()
    result = _save_deployment("test-app", path, "", "main", "echo 1", "echo 2", "custom")
    assert result is True
    
    cfg = load_config()
    assert "test-app" in cfg["deployments"]
    assert cfg["deployments"]["test-app"]["build_command"] == "echo 1"
