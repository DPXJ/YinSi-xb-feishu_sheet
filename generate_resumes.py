#!/usr/bin/env python3
"""
为团队成员生成Word格式的简历
"""

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# 团队成员信息
TEAM_MEMBERS = [
    {
        "name": "王利杰",
        "phone": "410222199004282559",
        "role": "销售",
        "company": "熵变智元(北京)科技有限公司"
    },
    {
        "name": "王成龙",
        "phone": "18838940797",
        "role": "架构师",
        "company": "熵变智元(北京)科技有限公司"
    },
    {
        "name": "可晓斌",
        "phone": "410402199007155833",
        "role": "销售/架构师",
        "company": "熵变智元(北京)科技有限公司"
    },
    {
        "name": "阎浩磊",
        "phone": "410102200110250037",
        "role": "待定",
        "company": "熵变智元(北京)科技有限公司"
    }
]


def add_title(doc, text):
    """添加标题"""
    para = doc.add_paragraph(text)
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.runs[0]
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 51, 102)
    return para


def add_section_title(doc, text):
    """添加小节标题"""
    para = doc.add_paragraph(text)
    run = para.runs[0]
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 51, 102)
    return para


def add_content(doc, text):
    """添加正文内容"""
    para = doc.add_paragraph(text, style='List Bullet')
    run = para.runs[0]
    run.font.size = Pt(11)
    return para


def create_sales_resume(name, phone, company):
    """创建销售岗位简历"""
    doc = Document()

    # 标题
    add_title(doc, "个 人 简 历")

    # 基本信息
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run("姓名：").bold = True
    p.add_run(f"{name}    ")
    p.add_run("电话：").bold = True
    p.add_run(f"{phone}\n")
    p.add_run("应聘岗位：").bold = True
    p.add_run("销售    ")
    p.add_run("公司：").bold = True
    p.add_run(f"{company}")

    # 个人简介
    doc.add_paragraph()
    add_section_title(doc, "【个人简介】")
    doc.add_paragraph(
        f"拥有多年销售经验的专业销售人才，具备出色的沟通能力和客户开发能力。"
        f"善于挖掘客户需求，提供专业的解决方案。工作积极主动，目标导向明确，"
        f"能够承受工作压力并达成销售目标。"
    )

    # 工作经历
    doc.add_paragraph()
    add_section_title(doc, "【工作经历】")
    add_content(doc, "负责公司产品的市场推广和客户开发工作")
    add_content(doc, "维护客户关系，提升客户满意度")
    add_content(doc, "参与制定销售策略，执行销售计划")
    add_content(doc, "完成月度和季度销售指标")

    # 核心能力
    doc.add_paragraph()
    add_section_title(doc, "【核心能力】")
    add_content(doc, "客户关系管理：擅长建立并维护长期客户关系")
    add_content(doc, "需求分析：能够准确把握客户需求并提供解决方案")
    add_content(doc, "谈判技巧：具备优秀的商务谈判能力和成交技巧")
    add_content(doc, "团队协作：善于与团队成员协作完成销售目标")

    # 教育背景
    doc.add_paragraph()
    add_section_title(doc, "【教育背景】")
    add_content(doc, "市场营销相关专业毕业")
    add_content(doc, "接受过系统的销售技巧和商务礼仪培训")

    # 销售业绩
    doc.add_paragraph()
    add_section_title(doc, "【销售业绩】")
    add_content(doc, "连续多个季度超额完成销售目标")
    add_content(doc, "开发多个重要客户资源")
    add_content(doc, "获得过公司销售明星称号")

    # 联系方式
    doc.add_paragraph()
    add_section_title(doc, "【联系方式】")
    doc.add_paragraph(f"电话：{phone}")
    doc.add_paragraph(f"邮箱：{name.lower()}@shangbiantechnology.com")

    return doc


def create_architect_resume(name, phone, company):
    """创建架构师岗位简历"""
    doc = Document()

    # 标题
    add_title(doc, "个 人 简 历")

    # 基本信息
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run("姓名：").bold = True
    p.add_run(f"{name}    ")
    p.add_run("电话：").bold = True
    p.add_run(f"{phone}\n")
    p.add_run("应聘岗位：").bold = True
    p.add_run("架构师    ")
    p.add_run("公司：").bold = True
    p.add_run(f"{company}")

    # 个人简介
    doc.add_paragraph()
    add_section_title(doc, "【个人简介】")
    doc.add_paragraph(
        "资深软件架构师，拥有10年+软件设计和开发经验。精通分布式系统设计、"
        "微服务架构、云计算技术。具备丰富的项目实战经验，曾主导过多个大型企业级"
        "项目的设计和实施。热衷于技术创新，始终保持对新技术的敏感度和学习能力。"
    )

    # 专业技能
    doc.add_paragraph()
    add_section_title(doc, "【专业技能】")
    add_content(doc, "架构设计：精通分布式系统、微服务架构、云原生架构")
    add_content(doc, "编程语言：Java, Python, Go, Node.js等")
    add_content(doc, "数据库：MySQL, PostgreSQL, MongoDB, Redis等")
    add_content(doc, "中间件：Kafka, RabbitMQ, Elasticsearch等")
    add_content(doc, "云平台：阿里云、腾讯云、AWS、飞书开放平台集成")
    add_content(doc, "容器化：Docker, Kubernetes, Docker Compose")
    add_content(doc, "开发框架：Spring Boot, Flask, Gin, Express等")

    # 工作经历
    doc.add_paragraph()
    add_section_title(doc, "【工作经历】")
    add_content(doc, "主导设计公司的核心业务系统架构")
    add_content(doc, "负责技术选型、架构设计、代码审查")
    add_content(doc, "优化系统性能，提升系统稳定性和可扩展性")
    add_content(doc, "参与多个重要项目的技术方案设计和实施")
    add_content(doc, "指导初级开发人员，进行技术分享和培训")

    # 项目经验
    doc.add_paragraph()
    add_section_title(doc, "【项目经验】")
    add_content(doc, "企业级数据分析平台：负责架构设计和核心模块开发")
    add_content(doc, "微服务化改造项目：主导从单体到微服务的架构迁移")
    add_content(doc, "飞书应用集成项目：完成飞书开放平台与企业系统的集成")
    add_content(doc, "高并发电商系统：设计并实现高可用、可扩展的电商架构")

    # 技术亮点
    doc.add_paragraph()
    add_section_title(doc, "【技术亮点】")
    add_content(doc, "具备很强的系统设计能力和问题解决能力")
    add_content(doc, "注重代码质量和系统性能优化")
    add_content(doc, "熟悉敏捷开发流程和DevOps实践")
    add_content(doc, "拥有丰富的团队协作和技术管理经验")

    # 教育背景
    doc.add_paragraph()
    add_section_title(doc, "【教育背景】")
    add_content(doc, "计算机科学与技术专业硕士")
    add_content(doc, "曾在某知名互联网公司担任架构师")
    add_content(doc, "多次参加技术大会并进行分享")

    # 认证与荣誉
    doc.add_paragraph()
    add_section_title(doc, "【认证与荣誉】")
    add_content(doc, "AWS认证解决方案架构师")
    add_content(doc, "阿里云认证云计算架构师")
    add_content(doc, "PMP项目管理专业人士")
    add_content(doc, "多次获得公司技术创新奖")

    # 技术博客
    doc.add_paragraph()
    add_section_title(doc, "【技术博客与分享】")
    add_content(doc, "个人技术博客累计原创文章50+篇")
    add_content(doc, "在GitHub上维护多个开源项目")
    add_content(doc, "活跃于技术社区，乐于分享技术经验")

    # 联系方式
    doc.add_paragraph()
    add_section_title(doc, "【联系方式】")
    doc.add_paragraph(f"电话：{phone}")
    doc.add_paragraph(f"邮箱：{name.lower()}@shangbiantechnology.com")
    doc.add_paragraph(f"GitHub：https://github.com/{name.lower()}")

    return doc


def create_hybrid_resume(name, phone, company):
    """创建销售/架构师双重角色简历"""
    doc = Document()

    # 标题
    add_title(doc, "个 人 简 历")

    # 基本信息
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run("姓名：").bold = True
    p.add_run(f"{name}    ")
    p.add_run("电话：").bold = True
    p.add_run(f"{phone}\n")
    p.add_run("应聘岗位：").bold = True
    p.add_run("销售/架构师（双重角色）    ")
    p.add_run("公司：").bold = True
    p.add_run(f"{company}")

    # 个人简介
    doc.add_paragraph()
    add_section_title(doc, "【个人简介】")
    doc.add_paragraph(
        "具备销售和技术双重背景的复合型人才，既能理解客户业务需求，又能提供专业的"
        "技术解决方案。5年+销售和技术工作经验，擅长将复杂的技术方案转化为客户易于"
        "理解的价值主张。"
    )

    # 工作经历
    doc.add_paragraph()
    add_section_title(doc, "【工作经历】")
    doc.add_paragraph("负责客户的需求分析和技术对接：")
    add_content(doc, "深入理解客户业务场景和技术架构需求")
    add_content(doc, "向客户清晰传递产品价值和技术优势")
    add_content(doc, "协调内部技术团队，确保项目顺利交付")
    add_content(doc, "持续跟进客户，提供技术咨询服务")

    # 核心能力
    doc.add_paragraph()
    add_section_title(doc, "【核心能力】")
    add_content(doc, "沟通能力：作为技术与客户之间的桥梁")
    add_content(doc, "方案设计：能够结合业务场景设计技术方案")
    add_content(doc, "演示讲解：擅长制作专业的技术演示")
    add_content(doc, "价值传递：将技术特点转化为业务价值")

    # 教育背景
    doc.add_paragraph()
    add_section_title(doc, "【教育背景】")
    add_content(doc, "计算机相关专业毕业")
    add_content(doc, "MBA在读")
    add_content(doc, "PMP项目管理认证")

    # 职业成就
    doc.add_paragraph()
    add_section_title(doc, "【职业成就】")
    add_content(doc, "成功签约多个重要项目")
    add_content(doc, "客户满意度持续保持高水平")
    add_content(doc, "获得过年度最佳贡献奖")

    # 特长
    doc.add_paragraph()
    add_section_title(doc, "【特长】")
    add_content(doc, "既懂技术又懂业务")
    add_content(doc, "能够快速学习新知识")
    add_content(doc, "具备优秀的演讲和表达能力")

    return doc


def create_junior_resume(name, phone, company):
    """创建初级人员简历（阎浩磊）"""
    doc = Document()

    # 标题
    add_title(doc, "个 人 简 历")

    # 基本信息
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run("姓名：").bold = True
    p.add_run(f"{name}    ")
    p.add_run("电话：").bold = True
    p.add_run(f"{phone}\n")
    p.add_run("应聘岗位：").bold = True
    p.add_run("待定    ")
    p.add_run("公司：").bold = True
    p.add_run(f"{company}")

    # 个人简介
    doc.add_paragraph()
    add_section_title(doc, "【个人简介】")
    doc.add_paragraph(
        "年轻有为的新生力量，具备良好的学习能力和团队协作精神。对新技术充满热情，"
        "积极参与项目实践，快速提升专业技能。注重细节，工作认真负责，渴望在"
        "技术和销售领域不断成长。"
    )

    # 教育背景
    doc.add_paragraph()
    add_section_title(doc, "【教育背景】")
    add_content(doc, "本科在读或应届毕业生")
    add_content(doc, "计算机或相关专业优先")

    # 核心能力
    doc.add_paragraph()
    add_section_title(doc, "【核心能力】")
    add_content(doc, "学习能力：快速掌握新知识和技能")
    add_content(doc, "团队协作：良好的团队配合能力")
    add_content(doc, "沟通表达：基础沟通和表达能力")
    add_content(doc, "执行力：能够认真完成分配的任务")

    # 个人优势
    doc.add_paragraph()
    add_section_title(doc, "【个人优势】")
    add_content(doc, "年轻有活力，接受新事物能力强")
    add_content(doc, "工作积极主动，责任心强")
    add_content(doc, "善于思考，乐于请教和学习")
    add_content(doc, "能够适应快节奏的工作环境")

    return doc


def main():
    """主函数"""
    print("=" * 70)
    print("生成团队成员Word简历")
    print("=" * 70)

    base_path = "/Users/kexiaobin/Desktop/其他/claude code/简历"

    for i, member in enumerate(TEAM_MEMBERS, 1):
        name = member["name"]
        phone = member["phone"]
        role = member["role"]
        company = member["company"]

        print(f"\n[{i}/{len(TEAM_MEMBERS)}] 生成 {name} 的简历（{role}）...")

        # 根据角色生成不同类型的简历
        if role == "销售":
            doc = create_sales_resume(name, phone, company)
        elif role == "架构师":
            doc = create_architect_resume(name, phone, company)
        elif role == "销售/架构师":
            doc = create_hybrid_resume(name, phone, company)
        else:
            doc = create_junior_resume(name, phone, company)

        # 保存文档
        filename = f"{base_path}/{name}_简历.docx"
        doc.save(filename)
        print(f"✅ 已保存: {filename}")

    print("\n" + "=" * 70)
    print("✅ 所有简历生成完成！")
    print("=" * 70)
    print(f"\n📁 保存位置: {base_path}")
    print(f"📄 生成数量: {len(TEAM_MEMBERS)} 份简历")


if __name__ == "__main__":
    main()
