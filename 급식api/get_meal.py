import urllib.request
import urllib.parse
import datetime
import json
import re

def get_school_info(school_name):
    url = "https://open.neis.go.kr/hub/schoolInfo"
    params = {
        "Type": "json",
        "SCHUL_NM": school_name
    }
    query_string = urllib.parse.urlencode(params)
    full_url = f"{url}?{query_string}"
    
    req = urllib.request.Request(full_url)
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode("utf-8"))
            
            if "schoolInfo" in data:
                # 첫 번째 결과 사용
                school = data["schoolInfo"][1]["row"][0]
                return school["ATPT_OFCDC_SC_CODE"], school["SD_SCHUL_CODE"], school["SCHUL_NM"]
            else:
                return None, None, None
    except Exception as e:
        print(f"학교 정보 조회 중 오류 발생: {e}")
        return None, None, None

def get_meal_info(office_code, school_code, date):
    url = "https://open.neis.go.kr/hub/mealServiceDietInfo"
    params = {
        "Type": "json",
        "ATPT_OFCDC_SC_CODE": office_code,
        "SD_SCHUL_CODE": school_code,
        "MLSV_YMD": date
    }
    query_string = urllib.parse.urlencode(params)
    full_url = f"{url}?{query_string}"
    
    req = urllib.request.Request(full_url)
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode("utf-8"))
            
            if "mealServiceDietInfo" in data:
                meals = data["mealServiceDietInfo"][1]["row"]
                return meals
            else:
                return None
    except Exception as e:
        print(f"급식 정보 조회 중 오류 발생: {e}")
        return None

def clean_menu(menu_str):
    # Remove allergy numbers like 1.2.3. and symbols like *
    menu_str = re.sub(r'[0-9\.]+', '', menu_str)
    menu_str = menu_str.replace('*', '')
    # Replace <br/> with newline
    menu_str = menu_str.replace('<br/>', '\n')
    return menu_str.strip()

def main():
    school_name = "자운고등학교"
    print(f"[{school_name}] 정보 조회 중...")
    
    office_code, school_code, exact_name = get_school_info(school_name)
    
    if not office_code:
        print("학교 정보를 찾을 수 없습니다.")
        return
        
    print(f"학교 검색 성공: {exact_name} (교육청코드: {office_code}, 학교코드: {school_code})")
    
    # Get today's date
    today = datetime.datetime.now()
    default_date_str = today.strftime("%Y%m%d")
    
    user_input = input(f"조회할 날짜를 입력하세요 (YYYYMMDD 형식, 기본값: 오늘 {default_date_str}): ")
    date_str = user_input.strip() if user_input.strip() else default_date_str
    
    print(f"\n--- {date_str} 급식 메뉴 ---")
    meals = get_meal_info(office_code, school_code, date_str)
    
    if meals:
        for meal in meals:
            meal_type = meal.get("MMEAL_SC_NM", "급식")
            menu = meal.get("DDISH_NM", "메뉴 없음")
            calories = meal.get("CAL_INFO", "칼로리 정보 없음")
            
            clean_menu_str = clean_menu(menu)
            print(f"\n[{meal_type}] - {calories}")
            print(clean_menu_str)
    else:
        print(f"해당 날짜의 급식 정보가 없습니다. (휴일이거나 급식이 없는 날일 수 있습니다)")

if __name__ == "__main__":
    main()
