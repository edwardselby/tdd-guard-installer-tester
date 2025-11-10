import pytest
import sys
from pathlib import Path

# Add lib to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / 'lib'))

from phase_detector import FlaskPhaseDetector


def test_detector_initializes():
    """Test that FlaskPhaseDetector can be instantiated"""
    detector = FlaskPhaseDetector()
    assert detector is not None


def test_detect_test_file_creation_triggers_red_setup():
    """Test that creating a new test file triggers tdd-red/test-setup phase"""
    detector = FlaskPhaseDetector()

    phase = detector.detect_phase(
        file_path='tests/test_auth.py',
        file_content='',
        tool_name='Write',
        current_phase='planning'
    )

    assert phase == 'tdd-red/test-setup'


def test_detect_test_assertions_when_using_flask_client():
    """Test that using Flask test client triggers test-assertions phase"""
    detector = FlaskPhaseDetector()

    file_content = """
def test_login(client):
    response = client.post('/auth/login', json={'username': 'test'})
    assert response.status_code == 200
"""

    phase = detector.detect_phase(
        file_path='tests/test_auth.py',
        file_content=file_content,
        tool_name='Edit',
        current_phase='tdd-red/test-setup'
    )

    assert phase == 'tdd-red/test-assertions'


def test_detect_route_implementation_triggers_green_routes():
    """Test that implementing routes triggers tdd-green/routes phase"""
    detector = FlaskPhaseDetector()

    phase = detector.detect_phase(
        file_path='app/routes/auth.py',
        file_content='from flask import Blueprint',
        tool_name='Write',
        current_phase='tdd-red/test-assertions'
    )

    assert phase == 'tdd-green/routes'


def test_detect_model_implementation_triggers_green_models():
    """Test that implementing models triggers tdd-green/models phase"""
    detector = FlaskPhaseDetector()

    phase = detector.detect_phase(
        file_path='app/models/user.py',
        file_content='from flask_sqlalchemy import SQLAlchemy',
        tool_name='Write',
        current_phase='tdd-green/routes'
    )

    assert phase == 'tdd-green/models'


def test_is_route_file_detects_routes_directory():
    """Test that route file detection works correctly"""
    detector = FlaskPhaseDetector()

    assert detector.is_route_file('app/routes/auth.py') == True
    assert detector.is_route_file('app/api/users.py') == True
    assert detector.is_route_file('app/models/user.py') == False


def test_is_model_file_detects_models_directory():
    """Test that model file detection works correctly"""
    detector = FlaskPhaseDetector()

    assert detector.is_model_file('app/models/user.py') == True
    assert detector.is_model_file('models/user.py') == True
    assert detector.is_model_file('app/routes/auth.py') == False
