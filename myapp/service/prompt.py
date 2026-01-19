from myapp.dao.chat import (
    update_prompt_config,
    get_prompt_template_by_key
)


def update_session_prompt(session_id, template_key, template_name,system_prompt,user_prompt,use_history,discriptor):
    update_prompt_config(session_id, template_key, template_name,system_prompt,user_prompt,use_history,discriptor)


def get_key_prompt(template_key):
    return get_prompt_template_by_key(template_key)