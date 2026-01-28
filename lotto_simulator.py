#!/usr/bin/env python3
"""
로또 번호 분석 프로그램 (시뮬레이션 버전)
- 실제 로또 당첨번호의 통계적 특성을 반영한 시뮬레이션 데이터 사용
- 가장 많이 나온 번호 상위 20개 추출
- 그 중 랜덤으로 6개 선택
"""

import random
from collections import Counter
from datetime import datetime

class LottoSimulator:
    def __init__(self):
        self.all_numbers = []
        
    def generate_simulated_data(self, num_draws=1000):
        """
        실제 로또 통계를 반영한 시뮬레이션 데이터 생성
        - 모든 번호가 거의 균등한 확률로 나타남 (실제 로또의 특성)
        - 약간의 자연스러운 편차 존재
        """
        print(f"시뮬레이션 데이터 생성 중: {num_draws}회차")
        print("※ 실제 로또 통계 패턴을 반영합니다\n")
        
        # 실제 로또 통계: 각 번호는 거의 균등하게 출현하지만 약간의 편차 존재
        # 1~45번까지 각 번호에 가중치 부여 (실제 통계 근사)
        weights = {}
        for i in range(1, 46):
            # 기본 가중치에 약간의 랜덤 변동 추가 (±15%)
            base_weight = 100
            variation = random.uniform(-15, 15)
            weights[i] = base_weight + variation
        
        # 각 회차마다 6개 번호 추출
        for draw_no in range(1, num_draws + 1):
            # 가중치를 고려한 무작위 추출
            numbers = random.choices(
                population=list(weights.keys()),
                weights=list(weights.values()),
                k=6
            )
            # 중복 제거 (실제 로또는 중복 없음)
            numbers = list(set(numbers))
            while len(numbers) < 6:
                additional = random.choices(
                    population=list(weights.keys()),
                    weights=list(weights.values()),
                    k=1
                )[0]
                if additional not in numbers:
                    numbers.append(additional)
            
            self.all_numbers.extend(numbers)
            
            if draw_no % 200 == 0:
                progress = (draw_no / num_draws) * 100
                print(f"진행중: {draw_no}회 완료 ({progress:.0f}%)")
        
        print(f"\n✓ 시뮬레이션 완료! 총 {len(self.all_numbers)}개의 번호 생성됨")
        print(f"  ({num_draws}회차의 데이터)\n")
    
    def analyze_frequency(self, top_n=20):
        """번호별 출현 빈도를 분석합니다"""
        if not self.all_numbers:
            print("데이터가 없습니다!")
            return []
        
        counter = Counter(self.all_numbers)
        most_common = counter.most_common(top_n)
        
        print(f"=" * 70)
        print(f"가장 많이 나온 로또 번호 TOP {top_n}")
        print(f"=" * 70)
        print(f"{'순위':<6}{'번호':<8}{'출현횟수':<12}{'출현율':<12}{'막대 그래프':<20}")
        print("-" * 70)
        
        total_numbers = len(self.all_numbers)
        max_count = most_common[0][1]
        top_numbers = []
        
        for rank, (number, count) in enumerate(most_common, 1):
            percentage = (count / total_numbers) * 100
            bar_length = int((count / max_count) * 30)
            bar = "█" * bar_length
            print(f"{rank:<6}{number:<8}{count:<12}{percentage:.2f}%{' '*6}{bar}")
            top_numbers.append(number)
        
        print("=" * 70)
        print()
        
        # 통계 정보
        avg_count = total_numbers / 45
        print(f"📊 통계 정보:")
        print(f"  • 전체 번호 추출 횟수: {total_numbers:,}회")
        print(f"  • 번호당 평균 출현 횟수: {avg_count:.1f}회")
        print(f"  • 최다 출현 번호: {most_common[0][0]}번 ({most_common[0][1]}회)")
        print(f"  • 최다/평균 비율: {most_common[0][1]/avg_count:.2f}배")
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
    
    def display_picks(self, numbers, combination_num):
        """선택된 번호를 시각적으로 표시합니다"""
        print(f"\n{'─' * 60}")
        print(f"  조합 #{combination_num}")
        print(f"{'─' * 60}")
        
        # 번호를 공 모양으로 표시 (색상 구분)
        ball_display = ""
        for num in numbers:
            if num <= 10:
                ball_display += f"🟡 {num:02d}  "
            elif num <= 20:
                ball_display += f"🔵 {num:02d}  "
            elif num <= 30:
                ball_display += f"🔴 {num:02d}  "
            elif num <= 40:
                ball_display += f"⚫ {num:02d}  "
            else:
                ball_display += f"🟢 {num:02d}  "
        
        print(f"  {ball_display}")
        print(f"{'─' * 60}")
        
        # 번호 통계
        sum_numbers = sum(numbers)
        avg_numbers = sum_numbers / len(numbers)
        odd_count = sum(1 for n in numbers if n % 2 == 1)
        even_count = len(numbers) - odd_count
        
        print(f"  분석: 합계={sum_numbers}, 평균={avg_numbers:.1f}, 홀수={odd_count}, 짝수={even_count}")

def main():
    print("\n" + "=" * 70)
    print(" " * 20 + "🍀 로또 번호 분석 프로그램 🍀")
    print("=" * 70)
    print()
    
    # 시뮬레이터 초기화
    simulator = LottoSimulator()
    
    # 사용자 입력
    print("시뮬레이션 옵션:")
    print("1. 최근 100회차 시뮬레이션")
    print("2. 최근 500회차 시뮬레이션 (권장)")
    print("3. 전체 1000회차 시뮬레이션")
    
    choice = input("\n선택 (1-3, 기본=2): ").strip()
    
    draw_counts = {'1': 100, '2': 500, '3': 1000}
    num_draws = draw_counts.get(choice, 500)
    
    print()
    
    # 시뮬레이션 데이터 생성
    simulator.generate_simulated_data(num_draws=num_draws)
    
    # 빈도 분석
    top_20_numbers = simulator.analyze_frequency(top_n=20)
    
    if not top_20_numbers:
        print("분석할 데이터가 없습니다.")
        return
    
    # 랜덤 추천
    print("=" * 70)
    print("🎲 상위 20개 번호에서 6개를 랜덤 추출합니다")
    print("=" * 70)
    
    # 여러 개 생성 옵션
    num_picks = input("\n생성할 번호 조합 개수 (1-10, 기본=5): ").strip()
    try:
        num_picks = int(num_picks) if num_picks else 5
        num_picks = min(max(num_picks, 1), 10)
    except:
        num_picks = 5
    
    print()
    for i in range(1, num_picks + 1):
        random_pick = simulator.generate_random_pick(top_20_numbers, 6)
        if random_pick:
            simulator.display_picks(random_pick, i)
    
    # 중요 고지사항
    print("\n" + "=" * 70)
    print("⚠️  중요 고지사항")
    print("=" * 70)
    print("1. 로또는 매회 독립적인 무작위 추첨입니다")
    print("2. 과거 데이터는 미래 당첨 번호 예측에 도움이 되지 않습니다")
    print("3. 모든 번호는 동일한 확률(1/45)을 가집니다")
    print("4. '자주 나온 번호'가 앞으로도 더 자주 나올 가능성은 없습니다")
    print("5. 이 프로그램은 통계 학습 및 재미 목적입니다")
    print()
    print("💡 도박 중독 예방:")
    print("   - 로또는 오락으로만 즐기세요")
    print("   - 여유 자금 범위 내에서만 구매하세요")
    print("   - 도박 문제 상담: 한국도박문제예방치유원 (1336)")
    print("=" * 70)
    print(f"\n생성 시각: {datetime.now().strftime('%Y년 %m월 %d일 %H:%M:%S')}")
    print()
    
    # 추가 통계 분석
    print("\n" + "=" * 70)
    print("📈 추가 통계 분석")
    print("=" * 70)
    
    # 구간별 분포
    ranges = {
        "1-10": [n for n in simulator.all_numbers if 1 <= n <= 10],
        "11-20": [n for n in simulator.all_numbers if 11 <= n <= 20],
        "21-30": [n for n in simulator.all_numbers if 21 <= n <= 30],
        "31-40": [n for n in simulator.all_numbers if 31 <= n <= 40],
        "41-45": [n for n in simulator.all_numbers if 41 <= n <= 45]
    }
    
    print("\n구간별 출현 분포:")
    for range_name, nums in ranges.items():
        count = len(nums)
        percentage = (count / len(simulator.all_numbers)) * 100
        bar = "█" * int(percentage)
        print(f"  {range_name:8} : {count:4}회 ({percentage:5.1f}%) {bar}")
    
    # 홀수/짝수 분포
    odd_nums = [n for n in simulator.all_numbers if n % 2 == 1]
    even_nums = [n for n in simulator.all_numbers if n % 2 == 0]
    
    print("\n홀수/짝수 분포:")
    print(f"  홀수: {len(odd_nums):4}회 ({len(odd_nums)/len(simulator.all_numbers)*100:.1f}%)")
    print(f"  짝수: {len(even_nums):4}회 ({len(even_nums)/len(simulator.all_numbers)*100:.1f}%)")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()
