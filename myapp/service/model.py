from myapp.dao.chat import (
    update_model_config,
    get_session_ai_config
)


def update_session_model(session_id, model_key, temperature):
    update_model_config(session_id, model_key, temperature)


def get_session_model(session_id):
    """
    返回:
    {
        model_key: str,
        temperature: float
    }
    """
    return get_session_ai_config(session_id)
