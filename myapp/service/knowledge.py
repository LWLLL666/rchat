# myapp/service/knowledge.py
from myapp.dao.tcm import search_herb_by_keyword


def build_tcm_knowledge_context(question, max_items=3):
    """
    从中药知识库中构建可注入 Prompt 的上下文
    """
    herbs = search_herb_by_keyword(question, limit=max_items)

    if not herbs:
        return ""

    blocks = []
    for h in herbs:
        block = f"""
【中药名】{h[0]}
【别名】{h[1] or '无'}
【性味】{h[2] or '无'}
【归经】{h[3] or '无'}
【功效】{h[4] or '无'}
【主治】{h[5] or '无'}
【用法用量】{h[6] or '无'}
【禁忌】{h[7] or '无'}
"""
        blocks.append(block.strip())

    context = "\n\n".join(blocks)

    return f"""
以下内容来自中药知识库，仅供参考，请结合临床经验与现代医学判断：

{context}
"""
