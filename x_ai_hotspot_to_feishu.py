#!/usr/bin/env python3
"""
X平台AI热点自动推送飞书多维表格

功能：
1. 从X平台获取AI相关热门推文（Top 20）
2. 创建/更新飞书多维表格
3. 定时执行：每天6:00和19:00

使用方法：
python3 x_ai_hotspot_to_feishu.py
"""

import requests
import json
from datetime import datetime
import time
from dateutil import parser as date_parser

# ==================== 配置区域 ====================

# X平台API配置
X_API_KEY = "c4ea7a0daemsh0effc10f0c81b7ap15bd1ejsn351f4b2f7df5"
X_API_URL = "https://twitter303.p.rapidapi.com/twitter/api/search/Keyword/"

# 搜索参数配置（根据测试结果优化）
SEARCH_PARAMS = {
    "keyword": "AI min_faves:100",  # 简化参数，API不支持复杂布尔运算
    "search_type": "Top",  # Top=热门, Latest=最新
    "cursor": ""
}

# 飞书配置
FEISHU_APP_ID = "cli_a871be56b7fd500d"
FEISHU_APP_SECRET = "pDAZMoOfj1t3wRX4WbBsweWz5lNqMNuW"
FEISHU_TABLE_NAME = "X平台AI热点Top20"  # 新建表格名称

# 数据文件（用于调试）
DATA_FILE = "/tmp/x_ai_hotspot_data.json"

# 表格配置文件（用于复用现有表格）
TABLE_CONFIG_FILE = "/tmp/x_ai_feishu_table_config.json"

# ================================================

def format_date_to_number(date_str):
    """将Twitter日期格式转换为数字格式（如：20260106）"""
    try:
        # Twitter日期格式示例: "Tue Jan 06 16:51:52 +0000 2026"
        dt = date_parser.parse(date_str)
        return dt.strftime('%Y%m%d')  # 返回 20260106 格式
    except:
        # 如果解析失败，返回原字符串
        return date_str


def get_x_hotspots():
    """从X平台获取AI热点推文"""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 🔍 正在获取X平台AI热点...")

    headers = {
        "content-type": "application/json",
        "X-RapidAPI-Key": X_API_KEY,
        "X-RapidAPI-Host": "twitter303.p.rapidapi.com"
    }

    try:
        response = requests.post(X_API_URL, json=SEARCH_PARAMS, headers=headers, timeout=15)

        if response.status_code != 200:
            print(f"❌ API请求失败: {response.status_code}")
            print(f"响应: {response.text[:500]}")
            return None

        data = response.json()
        print("✅ API请求成功！")

        # 保存原始数据
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"💾 原始数据已保存到: {DATA_FILE}")

        # 解析推文数据
        hotspots = parse_tweets(data)

        if hotspots:
            print(f"✅ 成功解析 {len(hotspots)} 条AI热点推文")

        return hotspots

    except Exception as e:
        print(f"❌ 获取数据失败: {str(e)}")
        return None


def parse_tweets(data):
    """解析Twitter API返回的数据"""
    hotspots = []

    try:
        # 导航到timeline instructions
        instructions = data['data']['search_by_raw_query']['search_timeline']['timeline']['instructions']

        entries = []
        for instr in instructions:
            if instr['type'] == 'TimelineAddEntries':
                entries = instr['entries']
                break

        print(f"📊 获取到 {len(entries)} 条原始数据，开始解析...")

        # 跳过第一个entry（用户列表），从第二个开始处理推文
        tweet_entries = [e for e in entries if 'tweet_results' in e.get('content', {}).get('itemContent', {})]

        print(f"📊 找到 {len(tweet_entries)} 条推文数据")

        count = 0
        for entry in tweet_entries:
            if count >= 20:  # 只要前20条
                break

            # 过滤广告
            if 'content' not in entry:
                continue

            try:
                item_content = entry['content']['itemContent']
                if 'tweet_results' not in item_content:
                    continue

                tweet_result = item_content['tweet_results']['result']
                legacy = tweet_result['legacy']
                user_core = tweet_result['core']['user_results']['result']['core']

                # 提取数据
                full_text = legacy.get('full_text', '')
                screen_name = user_core.get('screen_name', '')
                author_name = user_core.get('name', '')
                tweet_id = tweet_result['rest_id']
                tweet_url = f"https://x.com/{screen_name}/status/{tweet_id}"

                # 提取外部链接
                external_urls = []
                if 'entities' in legacy and 'urls' in legacy['entities']:
                    external_urls = [u['expanded_url'] for u in legacy['entities']['urls'] if u.get('expanded_url')]

                # 计算热度（点赞+转发*2）
                hot_score = legacy.get('favorite_count', 0) + legacy.get('retweet_count', 0) * 2

                # 转换日期格式为数字格式
                publish_date = legacy.get('created_at', '')
                publish_date_formatted = format_date_to_number(publish_date)

                hotspot = {
                    'rank': count + 1,
                    'publish_time': publish_date_formatted,
                    'author': f"@{screen_name}",
                    'author_name': author_name,
                    'content': full_text,
                    'favorites': legacy.get('favorite_count', 0),
                    'retweets': legacy.get('retweet_count', 0),
                    'tweet_url': tweet_url,
                    'external_url': external_urls[0] if external_urls else '',
                    'hot_score': hot_score
                }

                hotspots.append(hotspot)
                count += 1

            except Exception as e:
                print(f"⚠️  解析单条推文失败: {str(e)}")
                continue

        return hotspots

    except KeyError as e:
        print(f"❌ 数据解析错误（API结构可能变更）: {str(e)}")
        print(f"📄 数据键: {list(data.keys())}")
        return []


def get_feishu_token():
    """获取飞书访问令牌"""
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    response = requests.post(url, json={
        "app_id": FEISHU_APP_ID,
        "app_secret": FEISHU_APP_SECRET
    })

    data = response.json()
    if data.get("code") == 0:
        return data.get("tenant_access_token")
    else:
        raise Exception(f"获取飞书令牌失败: {data.get('msg')}")


def get_existing_table(token):
    """从本地配置文件读取现有表格信息"""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 🔍 正在查找现有表格配置...")

    try:
        import os
        if os.path.exists(TABLE_CONFIG_FILE):
            with open(TABLE_CONFIG_FILE, 'r', encoding='utf-8') as f:
                config = json.load(f)

            app_token = config.get('app_token')
            table_id = config.get('table_id')

            if app_token and table_id:
                # 验证表格是否仍然存在（通过获取表格列表）
                url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables"
                headers = {
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json"
                }

                response = requests.get(url, headers=headers)
                if response.status_code == 200:
                    data = response.json()
                    if data.get("code") == 0 and "data" in data and "items" in data["data"]:
                        # 检查table_id是否在列表中
                        for table in data["data"]["items"]:
                            if table.get("table_id") == table_id:
                                print(f"✅ 找到现有表格配置！")
                                print(f"   App Token: {app_token}")
                                print(f"   Table ID: {table_id}")
                                return app_token, table_id

        print("📋 未找到现有表格配置，将创建新表格")
        return None, None

    except Exception as e:
        print(f"⚠️  读取配置文件失败: {str(e)}")
        print(f"   提示: 将创建新表格")
        return None, None


def save_table_config(app_token, table_id):
    """保存表格配置到本地文件"""
    try:
        config = {
            'app_token': app_token,
            'table_id': table_id,
            'table_name': FEISHU_TABLE_NAME,
            'created_at': datetime.now().isoformat()
        }

        with open(TABLE_CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)

        print(f"💾 表格配置已保存到: {TABLE_CONFIG_FILE}")

    except Exception as e:
        print(f"⚠️  保存配置文件失败: {str(e)}")


def create_feishu_table(token):
    """创建新的飞书多维表格"""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 📊 正在创建飞书多维表格...")

    url = "https://open.feishu.cn/open-apis/bitable/v1/apps"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    response = requests.post(url, headers=headers, json={"name": FEISHU_TABLE_NAME})
    data = response.json()

    if data.get("code") != 0:
        raise Exception(f"创建表格失败: {data.get('msg')}")

    app_token = data["data"]["app"]["app_token"]
    table_id = data["data"]["app"]["default_table_id"]

    print(f"✅ 表格创建成功！")
    print(f"   App Token: {app_token}")
    print(f"   Table ID: {table_id}")

    # 保存配置到本地
    save_table_config(app_token, table_id)

    return app_token, table_id


def get_or_create_table(token):
    """获取现有表格或创建新表格"""
    # 先尝试获取现有表格
    app_token, table_id = get_existing_table(token)

    if app_token and table_id:
        return app_token, table_id, False  # False 表示使用现有表格
    else:
        # 创建新表格
        app_token, table_id = create_feishu_table(token)
        return app_token, table_id, True  # True 表示新建表格


def create_table_fields(token, app_token, table_id):
    """创建表格字段"""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 🔧 正在创建表格字段...")

    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/fields"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # 删除默认字段
    default_fields = ["Name", "Status", "Notes"]
    for field_name in default_fields:
        # 先获取字段列表
        list_resp = requests.get(url, headers=headers)
        if list_resp.status_code == 200:
            fields_data = list_resp.json()
            if fields_data.get("code") == 0 and "data" in fields_data:
                for field in fields_data["data"]["items"]:
                    if field["field_name"] in default_fields:
                        # 删除字段
                        delete_url = f"{url}/{field['field_id']}"
                        requests.delete(delete_url, headers=headers)

    # 创建新字段（优化后的字段列表）
    # 数字字段需要设置 formatter 为 "0" 以显示整数（无小数点）
    fields = [
        {"field_name": "创建时间", "type": 1},  # 文本，记录数据插入时间
        {"field_name": "排名", "type": 2, "property": {"formatter": "0"}},  # 数字，整数格式
        {"field_name": "发布时间", "type": 1},  # 文本
        {"field_name": "作者名称", "type": 1},
        {"field_name": "推文内容", "type": 1},  # 多行文本也用type 1
        {"field_name": "点赞数", "type": 2, "property": {"formatter": "0"}},  # 数字，整数格式
        {"field_name": "转发数", "type": 2, "property": {"formatter": "0"}},  # 数字，整数格式
        {"field_name": "推文链接", "type": 1},  # URL
        {"field_name": "外部链接", "type": 1},
        {"field_name": "热度指数", "type": 2, "property": {"formatter": "0"}},  # 数字，整数格式
    ]

    for field in fields:
        response = requests.post(url, headers=headers, json=field)
        if response.status_code == 200:
            print(f"   ✅ 创建字段: {field['field_name']}")
        else:
            print(f"   ⚠️  创建字段失败: {field['field_name']}")


def insert_data_to_feishu(token, app_token, table_id, hotspots, wait_for_fields=False):
    """插入数据到飞书表格（使用批量创建API）"""
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 📝 正在插入数据到飞书表格...")

    # 等待字段创建生效（仅新建表格时需要）
    if wait_for_fields:
        import time
        print("   ⏳ 等待字段创建完成...")
        time.sleep(5)

    # 使用批量创建API
    url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{table_id}/records/batch_create"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    # 准备记录数据（必须包装在fields中）
    records = []
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')  # 当前插入时间
    for spot in hotspots:
        record = {
            "fields": {
                "作者": spot['author'],  # 使用"作者"字段（主字段）
                "排名": int(spot['rank']),  # 确保是数字
                "发布时间": spot['publish_time'],
                "作者名称": spot['author_name'],
                "推文内容": spot['content'][:500],
                "点赞数": int(spot['favorites']),  # 确保是数字
                "转发数": int(spot['retweets']),  # 确保是数字
                "推文链接": spot['tweet_url'],
                "外部链接": spot['external_url'],
                "热度指数": int(spot['hot_score']),  # 确保是数字
                "创建时间": current_time  # 新记录添加创建时间
            }
        }
        records.append(record)

    body = {
        "records": records
    }

    response = requests.post(url, headers=headers, json=body)
    data = response.json()

    if data.get("code") == 0:
        print(f"✅ 成功插入 {len(records)} 条数据！")
        return True
    else:
        print(f"❌ 插入数据失败: {data.get('msg')}")
        print(f"   错误码: {data.get('code')}")
        print(f"   提示: {data}")
        return False


def main():
    """主函数"""
    print("=" * 70)
    print("X平台AI热点 → 飞书多维表格")
    print("=" * 70)
    print(f"执行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"搜索关键词: {SEARCH_PARAMS['keyword']}")
    print(f"排序方式: {SEARCH_PARAMS['search_type']}")
    print("-" * 70)

    # 步骤1: 获取X平台数据
    hotspots = get_x_hotspots()

    if not hotspots:
        print("\n❌ 未获取到数据，任务终止")
        return

    print(f"\n📊 数据预览（前3条）:")
    for i, spot in enumerate(hotspots[:3], 1):
        print(f"\n{i}. {spot['author']} - 热度: {spot['hot_score']}")
        print(f"   内容: {spot['content'][:80]}...")

    # 步骤2: 获取飞书令牌
    try:
        token = get_feishu_token()
        print(f"\n✅ 飞书令牌获取成功")
    except Exception as e:
        print(f"\n❌ 飞书认证失败: {str(e)}")
        return

    # 步骤3: 获取或创建表格
    try:
        app_token, table_id, is_new_table = get_or_create_table(token)

        # 步骤4: 如果是新表格，创建字段
        if is_new_table:
            create_table_fields(token, app_token, table_id)

        # 步骤5: 插入数据
        success = insert_data_to_feishu(token, app_token, table_id, hotspots, wait_for_fields=is_new_table)

        if success:
            print("\n" + "=" * 70)
            print("✅ 任务完成！数据已成功推送到飞书多维表格")
            print(f"📊 表格名称: {FEISHU_TABLE_NAME}")
            print(f"📈 数据条数: {len(hotspots)}")
            print(f"🔗 访问链接: https://bytedance.feishu.cn/base/{app_token}")
            if not is_new_table:
                print("💡 已使用现有表格，新数据已追加到表格中")
            print("=" * 70)

    except Exception as e:
        print(f"\n❌ 飞书操作失败: {str(e)}")
        return


if __name__ == "__main__":
    main()
