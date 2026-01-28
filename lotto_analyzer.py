#!/usr/bin/env python3
"""
로또 번호 분석 프로그램
- 동행복권 사이트에서 역대 당첨번호 수집
- 가장 많이 나온 번호 상위 20개 추출
- 그 중 랜덤으로 6개 선택
"""

import requests
from bs4 import BeautifulSoup
from collections import Counter
import random
import time
from datetime import datetime

class LottoAnalyzer:
    def __init__(self):
        self.base_url = "https://www.dhlottery.co.kr/gameResult.do?method=byWin"
        self.all_numbers = []
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def fetch_draw_result(self, draw_no):
        """특정 회차의 당첨 번호를 가져옵니다"""
        try:
            url = f"{self.base_url}&drwNo={draw_no}"
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 당첨 번호 추출
            numbers = []
            num_elements = soup.select('.ball_645')
            
            for elem in num_elements[:6]:  # 보너스 번호 제외, 메인 번호 6개만
                try:
                    num = int(elem.get_text().strip())
                    if 1 <= num <= 45:
                        numbers.append(num)
                except:
                    continue
            
            return numbers if len(numbers) == 6 else None
            
        except Exception as e:
            print(f"회차 {draw_no} 가져오기 실패: {e}")
            return None
    
    def get_latest_draw_number(self):
        """최신 회차 번호를 확인합니다"""
        try:
            response = requests.get(self.base_url, headers=self.headers, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 최신 회차 번호 찾기
            strong_tag = soup.find('strong', id='lottoDrwNo')
            if strong_tag:
                return int(strong_tag.get_text().strip())
            
            # 대체 방법
            return 1150  # 2026년 1월 기준 예상 회차
        except:
            return 1150
    
    def collect_all_numbers(self, start_draw=1, end_draw=None, sample_size=None):
        """모든 회차의 당첨 번호를 수집합니다"""
        if end_draw is None:
            end_draw = self.get_latest_draw_number()
        
        print(f"로또 당첨번호 수집 시작: {start_draw}회 ~ {end_draw}회")
        print(f"총 {end_draw - start_draw + 1}회차 데이터 수집 예정\n")
        
        # 샘플링 옵션 (전체 수집시 시간이 오래 걸리므로)
        if sample_size and sample_size < (end_draw - start_draw + 1):
            print(f"⚠️  전체가 아닌 최근 {sample_size}회차만 샘플링합니다\n")
            start_draw = end_draw - sample_size + 1
        
        total_draws = end_draw - start_draw + 1
        
        for draw_no in range(start_draw, end_draw + 1):
            numbers = self.fetch_draw_result(draw_no)
            
            if numbers:
                self.all_numbers.extend(numbers)
                if draw_no % 50 == 0 or draw_no == end_draw:
                    progress = ((draw_no - start_draw + 1) / total_draws) * 100
                    print(f"진행중: {draw_no}회 완료 ({progress:.1f}%) - 수집된 번호: {len(self.all_numbers)}개")
            
            # 서버 부하 방지를 위한 짧은 대기
            if draw_no % 10 == 0:
                time.sleep(0.5)
        
        print(f"\n✓ 수집 완료! 총 {len(self.all_numbers)}개의 번호 수집됨")
        print(f"  (약 {len(self.all_numbers) // 6}회차의 데이터)\n")
    
    def analyze_frequency(self, top_n=20):
        """번호별 출현 빈도를 분석합니다"""
        if not self.all_numbers:
            print("수집된 데이터가 없습니다!")
            return []
        
        counter = Counter(self.all_numbers)
        most_common = counter.most_common(top_n)
        
        print(f"=" * 60)
        print(f"가장 많이 나온 로또 번호 TOP {top_n}")
        print(f"=" * 60)
        print(f"{'순위':<6}{'번호':<6}{'출현횟수':<10}{'비율':<10}")
        print("-" * 60)
        
        total_numbers = len(self.all_numbers)
        top_numbers = []
        
        for rank, (number, count) in enumerate(most_common, 1):
            percentage = (count / total_numbers) * 100
            print(f"{rank:<6}{number:<6}{count:<10}{percentage:.2f}%")
            top_numbers.append(number)
        
        print("=" * 60)
        print()
        
        return top_numbers
    
    def generate_random_pick(self, pool_numbers, count=6):
        """주어진 번호 풀에서 랜덤하게 선택합니다"""
        if len(pool_numbers) < count:
            print(f"경고: 번호 풀이 부족합니다 ({len(pool_numbers)}개)")
            return None
        
        selected = random.sample(pool_numbers, count)
        selected.sort()
        return selected
    
    def display_picks(self, numbers):
        """선택된 번호를 시각적으로 표시합니다"""
        print("\n" + "🎱" * 30)
        print(f"   추천 로또 번호: {', '.join(map(str, numbers))}")
        print("🎱" * 30 + "\n")
        
        # 번호를 공 모양으로 표시
        ball_display = "  ".join([f"({num:02d})" for num in numbers])
        print(f"   {ball_display}\n")

def main():
    print("\n" + "=" * 60)
    print("🍀 로또 번호 분석 및 추천 프로그램 🍀")
    print("=" * 60)
    print()
    
    # 분석기 초기화
    analyzer = LottoAnalyzer()
    
    # 사용자 입력
    print("분석 옵션:")
    print("1. 최근 100회차 분석 (빠름)")
    print("2. 최근 500회차 분석 (권장)")
    print("3. 전체 회차 분석 (느림)")
    
    choice = input("\n선택 (1-3): ").strip()
    
    sample_sizes = {'1': 100, '2': 500, '3': None}
    sample_size = sample_sizes.get(choice, 500)
    
    print()
    
    # 데이터 수집
    analyzer.collect_all_numbers(sample_size=sample_size)
    
    # 빈도 분석
    top_20_numbers = analyzer.analyze_frequency(top_n=20)
    
    if not top_20_numbers:
        print("분석할 데이터가 없습니다.")
        return
    
    # 랜덤 추천
    print("📊 상위 20개 번호에서 6개를 랜덤 추출합니다...\n")
    
    # 여러 개 생성 옵션
    num_picks = input("생성할 번호 조합 개수 (기본 5개): ").strip()
    try:
        num_picks = int(num_picks) if num_picks else 5
        num_picks = min(max(num_picks, 1), 20)  # 1~20개 사이로 제한
    except:
        num_picks = 5
    
    print()
    for i in range(num_picks):
        random_pick = analyzer.generate_random_pick(top_20_numbers, 6)
        if random_pick:
            print(f"조합 #{i+1}")
            analyzer.display_picks(random_pick)
    
    # 통계 정보
    print("\n" + "=" * 60)
    print("📌 참고 정보")
    print("=" * 60)
    print("• 로또는 매회 독립적인 무작위 추첨입니다")
    print("• 과거 데이터는 미래 당첨 번호 예측에 도움이 되지 않습니다")
    print("• 모든 번호는 동일한 확률(1/45)을 가집니다")
    print("• 이 프로그램은 통계 학습 목적입니다")
    print("=" * 60)
    print(f"\n생성 시각: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

if __name__ == "__main__":
    main()
