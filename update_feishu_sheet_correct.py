#!/usr/bin/env python3
"""
更新飞书表格：添加团队成员信息
按照正确的字段结构和要求
"""

import requests
import json
from datetime import datetime

# ==================== 配置区域 ====================
APP_ID = "cli_a871be56b7fd500d"
APP_SECRET = "pDAZMoOfj1t3wRX4WbBsweWz5lNqMNuW"
SPREADSHEET_TOKEN = "AMbfsp0eVhgTgptSjLecWzPynDb"
SHEET_ID = "0uvGlM"

# 固定信息
VC_PARTNER_NAME = "熵变智元(北京)科技有限公司"
FILLER_NAME = "可晓斌"  # 填写人
FILLER_ROLE = "伙伴操盘手"  # 填写人角色
SUBMIT_DATE = datetime.now().strftime("%Y-%m-%d")  # 今天日期

# 团队成员信息
TEAM_MEMBERS = [
    {
        "name": "王利杰",
        "phone": "410222199004282559",
        "role": "面销",  # 销售对应面销
        "type": "在职人员（3个月以上）",
        "resume": "王利杰_简历.docx"
    },
    {
        "name": "王成龙",
        "phone": "18838940797",
        "role": "架构师",
        "type": "在职人员（3个月以上）",
        "resume": "王成龙_简历.docx"
    },
    {
        "name": "可晓斌",
        "phone": "410402199007155833",
        "role": "架构师",  # 可以是面销或架构师
        "type": "在职人员（3个月以上）",
        "resume": "可晓斌_简历.docx"
    },
    {
        "name": "阎浩磊",
        "phone": "410102200110250037",
        "role": "其他",  # 待定岗位选择其他
        "type": "新招募入职",  # 2001年出生，应该是新招募
        "resume": "阎浩磊_简历.docx"
    }
]

# 字段映射（按顺序）
FIELD_ORDER = [
    "序号",
    "VC合作伙伴名称",
    "填写人姓名",
    "填写人角色",
    "VC专职人员姓名",
    "VC人员岗位角色",
    "人员类型",
    "业务范围",
    "简历文件名",
    "提交日期"
]
# ================================================


def get_tenant_token():
    """获取访问令牌"""
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    response = requests.post(url, json={
        "app_id": APP_ID,
        "app_secret": APP_SECRET
    })
    data = response.json()
    if data.get("code") == 0:
        return data.get("tenant_access_token")
    else:
        raise Exception(f"获取令牌失败: {data.get('msg')}")


def read_sheet_data(token, spreadsheet_token, sheet_id):
    """读取工作表数据"""
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # 读取更大范围以确保获取所有数据
    range_str = f"{sheet_id}!A1:Z1000"
    url = f"https://open.feishu.cn/open-apis/sheets/v2/spreadsheets/{spreadsheet_token}/values/{range_str}"

    response = requests.get(url, headers=headers)
    data = response.json()

    if data.get("code") == 0:
        return data.get("data", {}).get("values", [])
    else:
        raise Exception(f"读取数据失败: {data.get('msg')}")


def clear_sheet_data(token, spreadsheet_token, sheet_id):
    """清除表格数据（从第2行开始，保留表头）"""
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # 删除从第2行开始的所有数据
    range_str = f"{sheet_id}!A2:Z1000"

    body = {
        "valueRange": {
            "range": range_str,
            "values": [[]]  # 空数据
        }
    }

    url = f"https://open.feishu.cn/open-apis/sheets/v2/spreadsheets/{spreadsheet_token}/values"
    response = requests.put(url, headers=headers, json=body)
    result = response.json()

    if result.get("code") == 0:
        return result.get("data", {})
    else:
        raise Exception(f"清除数据失败: {result.get('msg')}")


def write_data_to_sheet(token, spreadsheet_token, sheet_id, start_row, data_rows):
    """向工作表写入数据"""
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # 计算范围
    end_row = start_row + len(data_rows) - 1
    max_cols = max(len(row) for row in data_rows) if data_rows else 10
    range_str = f"{sheet_id}!A{start_row}:{chr(64+max_cols)}{end_row}"

    body = {
        "valueRange": {
            "range": range_str,
            "values": data_rows
        }
    }

    url = f"https://open.feishu.cn/open-apis/sheets/v2/spreadsheets/{spreadsheet_token}/values"
    response = requests.put(url, headers=headers, json=body)
    result = response.json()

    if result.get("code") == 0:
        return result.get("data", {})
    else:
        raise Exception(f"写入数据失败: {result.get('msg')}")


def prepare_data_rows(existing_headers):
    """准备要写入的数据行"""
    # 如果没有表头，使用默认字段顺序
    if not existing_headers:
        num_fields = len(FIELD_ORDER)
    else:
        num_fields = len(existing_headers)

    data_rows = []

    for i, member in enumerate(TEAM_MEMBERS, start=1):
        row = []

        # 按照字段顺序填充数据
        # 1. 序号
        row.append(str(i))

        # 2. VC合作伙伴名称
        row.append(VC_PARTNER_NAME)

        # 3. 填写人姓名
        row.append(FILLER_NAME)

        # 4. 填写人角色
        row.append(FILLER_ROLE)

        # 5. VC专职人员姓名
        row.append(member["name"])

        # 6. VC人员岗位角色
        row.append(member["role"])

        # 7. 人员类型
        row.append(member["type"])

        # 8. 业务范围（默认火山+其他业务）
        row.append("火山+其他业务")

        # 9. 简历文件名
        row.append(member["resume"])

        # 10. 提交日期
        row.append(SUBMIT_DATE)

        # 如果有更多字段，填充空值
        while len(row) < num_fields:
            row.append("")

        data_rows.append(row)

    return data_rows


def main():
    """主函数"""
    print("=" * 70)
    print("飞书表格更新：添加VC专职人员信息")
    print("=" * 70)

    try:
        # 步骤1: 获取访问令牌
        print("\n[步骤1/6] 获取访问令牌...")
        token = get_tenant_token()
        print("✅ 访问令牌获取成功")

        # 步骤2: 读取现有数据
        print("\n[步骤2/6] 读取现有数据...")
        existing_data = read_sheet_data(token, SPREADSHEET_TOKEN, SHEET_ID)

        print(f"✅ 现有数据: {len(existing_data)} 行")

        if len(existing_data) > 0:
            print(f"\n表头（第1行）:")
            headers = existing_data[0]
            for i, cell in enumerate(headers, 1):
                print(f"   列{i}: {cell}")

            # 显示现有数据内容
            if len(existing_data) > 1:
                print(f"\n现有数据内容:")
                for i, row in enumerate(existing_data[1:min(4, len(existing_data))], 2):
                    print(f"   第{i}行: {row}")

        # 步骤3: 准备新数据
        print(f"\n[步骤3/6] 准备新数据...")

        # 获取表头
        headers = existing_data[0] if existing_data else FIELD_ORDER

        # 准备数据行
        data_rows = prepare_data_rows(headers)

        print(f"   准备写入 {len(data_rows)} 行数据")
        print(f"\n   字段映射:")
        for i, field in enumerate(FIELD_ORDER, 1):
            print(f"     {i}. {field}")

        print(f"\n   数据预览（第1行）:")
        print(f"     {data_rows[0][:10]}")

        # 步骤4: 准备完整数据（表头 + 数据）
        print(f"\n[步骤4/6] 准备完整数据...")

        # 准备表头
        header_row = FIELD_ORDER[:]

        # 准备完整数据
        if len(existing_data) > 0:
            # 如果已有表头，使用现有表头
            all_rows = [existing_data[0]] + data_rows
            start_row = 2
        else:
            # 如果没有数据，写入表头和数据
            all_rows = [header_row] + data_rows
            start_row = 1

        print(f"   总行数（含表头）: {len(all_rows)}")
        print(f"   起始行: 第{start_row}行")

        # 步骤5: 写入新数据
        print(f"\n[步骤5/6] 写入数据（表头 + 内容）...")
        write_result = write_data_to_sheet(token, SPREADSHEET_TOKEN, SHEET_ID, start_row, all_rows)

        print(f"✅ 数据写入成功")
        if write_result.get("updates"):
            update_info = write_result["updates"]
            print(f"   更新范围: {update_info.get('updatedRange', 'N/A')}")
            print(f"   更新行数: {update_info.get('updatedRows', len(data_rows))}")
            print(f"   更新列数: {update_info.get('updatedColumns', len(FIELD_ORDER))}")
            print(f"   更新单元格: {update_info.get('updatedCells', 0)}")

        # 步骤6: 验证数据
        print(f"\n[步骤6/6] 验证数据...")
        final_data = read_sheet_data(token, SPREADSHEET_TOKEN, SHEET_ID)
        print(f"✅ 总行数: {len(final_data)}")

        if len(final_data) > 1:
            print(f"\n新添加的数据:")
            for i, row in enumerate(final_data[1:6], 2):
                print(f"   第{i}行: {row[:10]}")

        # 输出摘要
        print("\n" + "=" * 70)
        print("✅ 飞书表格更新完成！")
        print("=" * 70)

        print(f"\n📊 表格信息:")
        print(f"   表格: 2026年VC专职人员报备表")
        print(f"   Sheet ID: {SHEET_ID}")
        print(f"   总行数: {len(final_data)} 行（含表头）")

        print(f"\n👥 新增VC专职人员:")
        for i, member in enumerate(TEAM_MEMBERS, 1):
            print(f"   {i}. {member['name']}")
            print(f"      岗位: {member['role']}")
            print(f"      类型: {member['type']}")
            print(f"      简历: {member['resume']}")
            if i < len(TEAM_MEMBERS):
                print()

        print(f"\n📋 字段说明:")
        print(f"   • VC合作伙伴: {VC_PARTNER_NAME}")
        print(f"   • 填写人: {FILLER_NAME}")
        print(f"   • 填写角色: {FILLER_ROLE}")
        print(f"   • 提交日期: {SUBMIT_DATE}")

        print(f"\n🔗 表格访问链接:")
        print(f"   https://zcnotzbbokcu.feishu.cn/wiki/FCVVwRgLIiw84Qk7jERckKyNnwf?sheet={SHEET_ID}")

        return 0

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit(main())
