#!/usr/bin/env python3
"""
更新飞书表格：添加团队成员信息
最终版本 - 使用正确的sheet_id
"""

import requests
import json

# ==================== 配置区域 ====================
APP_ID = "cli_a871be56b7fd500d"
APP_SECRET = "pDAZMoOfj1t3wRX4WbBsweWz5lNqMNuW"
SPREADSHEET_TOKEN = "AMbfsp0eVhgTgptSjLecWzPynDb"
SHEET_ID = "0uvGlM"  # 从浏览器URL获取的sheet_id

# 团队成员信息
TEAM_MEMBERS = [
    {
        "name": "王利杰",
        "phone": "410222199004282559",
        "role": "销售",
        "company": "熵变智元(北京)科技有限公司",
        "resume": "王利杰_简历.docx"
    },
    {
        "name": "王成龙",
        "phone": "18838940797",
        "role": "架构师",
        "company": "熵变智元(北京)科技有限公司",
        "resume": "王成龙_简历.docx"
    },
    {
        "name": "可晓斌",
        "phone": "410402199007155833",
        "role": "销售/架构师",
        "company": "熵变智元(北京)科技有限公司",
        "resume": "可晓斌_简历.docx"
    },
    {
        "name": "阎浩磊",
        "phone": "410102200110250037",
        "role": "待定",
        "company": "熵变智元(北京)科技有限公司",
        "resume": "阎浩磊_简历.docx",
        "note": "新生力量（2001年出生）"
    }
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

    # 使用范围格式读取数据
    range_str = f"{sheet_id}!A1:Z1000"
    url = f"https://open.feishu.cn/open-apis/sheets/v2/spreadsheets/{spreadsheet_token}/values/{range_str}"

    response = requests.get(url, headers=headers)
    data = response.json()

    if data.get("code") == 0:
        return data.get("data", {}).get("values", [])
    else:
        raise Exception(f"读取数据失败: {data.get('msg')}")


def write_data_to_sheet(token, spreadsheet_token, sheet_id, start_row, data_rows):
    """向工作表写入数据"""
    url = f"https://open.feishu.cn/open-apis/sheets/v2/spreadsheets/{spreadsheet_token}/values"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # 计算范围：从start_row开始，A列到最后一列
    end_row = start_row + len(data_rows) - 1
    range_str = f"{sheet_id}!A{start_row}:Z{end_row}"

    body = {
        "valueRange": {
            "range": range_str,
            "values": data_rows
        }
    }

    response = requests.put(url, headers=headers, json=body)
    result = response.json()

    if result.get("code") == 0:
        return result.get("data", {})
    else:
        raise Exception(f"写入数据失败: {result.get('msg')}")


def main():
    """主函数"""
    print("=" * 70)
    print("飞书表格更新：添加团队成员信息")
    print("=" * 70)

    try:
        # 步骤1: 获取访问令牌
        print("\n[步骤1/5] 获取访问令牌...")
        token = get_tenant_token()
        print("✅ 访问令牌获取成功")

        # 步骤2: 显示配置信息
        print("\n[步骤2/5] 配置信息...")
        print(f"   Spreadsheet Token: {SPREADSHEET_TOKEN}")
        print(f"   Sheet ID: {SHEET_ID}")
        print(f"   新增成员数: {len(TEAM_MEMBERS)} 人")

        # 步骤3: 读取现有数据
        print(f"\n[步骤3/5] 读取现有数据...")
        existing_data = read_sheet_data(token, SPREADSHEET_TOKEN, SHEET_ID)

        print(f"✅ 现有数据: {len(existing_data)} 行")

        if len(existing_data) > 0:
            print(f"\n表头（第1行）:")
            for i, cell in enumerate(existing_data[0], 1):
                print(f"   列{i}: {cell}")

            # 显示前3条数据（如果有）
            if len(existing_data) > 1:
                print(f"\n现有数据示例:")
                for i, row in enumerate(existing_data[1:min(4, len(existing_data))], 2):
                    print(f"   第{i}行: {row[:6]}")

        # 步骤4: 准备新数据
        print(f"\n[步骤4/5] 准备新成员数据...")

        # 确定起始行（跳过表头）
        start_row = len(existing_data) + 1

        # 根据现有数据的列数准备新数据
        if len(existing_data) > 0:
            col_count = len(existing_data[0])
        else:
            col_count = 10  # 默认10列

        print(f"   起始行: 第{start_row}行")
        print(f"   列数: {col_count}")

        # 准备数据行
        new_rows = []
        for member in TEAM_MEMBERS:
            row = []
            for col in range(col_count):
                if col == 0:
                    row.append(member["name"])
                elif col == 1:
                    row.append(member["phone"])
                elif col == 2:
                    row.append(member["role"])
                elif col == 3:
                    row.append(member["company"])
                elif col == 4:
                    row.append(member.get("resume", ""))
                elif col == 5:
                    row.append(member.get("note", ""))
                else:
                    row.append("")  # 其他列为空

            new_rows.append(row)

            print(f"   ✅ {member['name']} - {member['role']}")

        # 步骤5: 写入数据
        print(f"\n[步骤5/5] 写入数据到表格...")

        # 调试：显示要写入的数据
        print(f"   准备写入 {len(new_rows)} 行数据:")
        for i, row in enumerate(new_rows[:2], 1):
            print(f"     第{i}行: {row[:6]}")

        result = write_data_to_sheet(token, SPREADSHEET_TOKEN, SHEET_ID, start_row, new_rows)

        print(f"   API响应: {json.dumps(result, ensure_ascii=False)}")

        print("✅ 数据写入成功")
        if result.get("updates"):
            update_info = result["updates"]
            print(f"   更新范围: {update_info.get('updatedRange', 'N/A')}")
            print(f"   更新行数: {update_info.get('updatedRows', len(new_rows))}")
            print(f"   更新列数: {update_info.get('updatedColumns', col_count)}")

        # 验证：读取最新数据
        print("\n验证：读取最新数据...")
        updated_data = read_sheet_data(token, SPREADSHEET_TOKEN, SHEET_ID)
        print(f"✅ 总行数: {len(updated_data)}")

        # 显示新添加的数据
        print(f"\n新添加的数据（最后{len(TEAM_MEMBERS)}行）:")
        for i, row in enumerate(updated_data[-len(TEAM_MEMBERS):], len(updated_data) - len(TEAM_MEMBERS) + 1):
            print(f"   第{i}行: {row[:6]}")

        # 输出摘要
        print("\n" + "=" * 70)
        print("✅ 飞书表格更新完成！")
        print("=" * 70)

        print(f"\n📊 表格信息:")
        print(f"   表格: 2026年VC专职人员报备表")
        print(f"   Sheet ID: {SHEET_ID}")
        print(f"   原有数据: {len(existing_data)} 行")
        print(f"   新增数据: {len(TEAM_MEMBERS)} 行")
        print(f"   总数据: {len(updated_data)} 行")

        print(f"\n👥 新增成员:")
        for member in TEAM_MEMBERS:
            print(f"   - {member['name']}: {member['role']} ({member['phone']})")

        print(f"\n📄 Word简历位置:")
        print(f"   /Users/kexiaobin/Desktop/其他/claude code/简历/")
        for member in TEAM_MEMBERS:
            print(f"   - {member['resume']}")

        print(f"\n🔗 表格访问链接:")
        print(f"   https://zcnotzbbokcu.feishu.cn/wiki/FCVVwRgLIiw84Qk7jERckKyNnwf?sheet={SHEET_ID}")

        print(f"\n💡 后续操作:")
        print(f"   1. 打开表格链接查看新添加的数据")
        print(f"   2. 根据实际情况调整其他字段")
        print(f"   3. 上传Word简历到附件字段（如有）")

        return 0

    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit(main())
