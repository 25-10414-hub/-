import urllib.request
import json
import csv
import ssl
from datetime import datetime, timedelta

def get_gold_prices_1year():
    # 금시세 차트 데이터를 가져오는 API 엔드포인트
    url = "https://koreagoldx.co.kr/api/price/chart/list"
    
    # 웹 브라우저에서의 요청인 것처럼 보이기 위한 헤더 설정
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Content-Type': 'application/json; charset=utf-8',
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'X-Requested-With': 'XMLHttpRequest',
        'Referer': 'https://koreagoldx.co.kr/price/gold'
    }
    
    # 오늘 날짜와 1년 전 날짜 계산
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    # 1년치(1Y) 금(Au) 시세 요청 데이터
    data = {
        "srchDt": "1Y",
        "type": "Au",
        "dataDateStart": start_date.strftime('%Y.%m.%d'),
        "dataDateEnd": end_date.strftime('%Y.%m.%d')
    }
    
    payload = json.dumps(data).encode('utf-8')
    req = urllib.request.Request(url, data=payload, headers=headers, method='POST')
    
    try:
        # SSL 인증서 오류 방지
        context = ssl._create_unverified_context()
        print(f"[{start_date.strftime('%Y.%m.%d')} ~ {end_date.strftime('%Y.%m.%d')}] 1년치 시세 데이터를 수집합니다...")
        
        with urllib.request.urlopen(req, context=context) as response:
            res_data = response.read().decode('utf-8')
            json_data = json.loads(res_data)
            
            data_list = json_data.get('list', [])
            print(f"성공적으로 {len(data_list)}건의 데이터를 가져왔습니다.")
            return data_list
            
    except Exception as e:
        print("데이터를 가져오는 중 오류가 발생했습니다:", e)
        return []

def save_to_csv(data_list, filename="gold_price_1year.csv"):
    if not data_list:
        print("저장할 데이터가 없습니다.")
        return
        
    # 저장할 컬럼 헤더 
    headers = ["날짜(date)", "살때 순금(s_pure)", "팔때 순금(p_pure)", "팔때 18K(p_18k)", "팔때 14K(p_14k)"]
    
    with open(filename, mode='w', encoding='utf-8-sig', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        
        for item in data_list:
            row = [
                item.get('date', ''),
                item.get('s_pure', ''),
                item.get('p_pure', ''),
                item.get('p_18k', ''),
                item.get('p_14k', '')
            ]
            writer.writerow(row)
            
    print(f"'{filename}' 파일로 정상적으로 저장되었습니다.")

if __name__ == "__main__":
    prices = get_gold_prices_1year()
    save_to_csv(prices)
