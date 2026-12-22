# 미래 투자 시나리오, 증거만큼만 대비하라 — 파이썬 코드판 10권의 예제

지은이 Jason Lee. 책에서 설명한 계산 원리를 **가상 숫자**로 작게 돌려 보는 예제 스크립트입니다.

## 구성

| 폴더 | 장 | 스크립트 |
|---|---|---|
| `ch01/` | 1장 화면 지도: 예순두 쪽이 한 사이트가 되는 법 | ch01_finder_synth.py<br>ch01_registry_synth.py |
| `ch02/` | 2장 공통 틀: 언어·테마·로고·움직임 | ch02_contrast_synth.py<br>ch02_setting_synth.py |
| `ch03/` | 3장 세 언어 판과 공개 문구 다듬기·묶음 검사 | ch03_manifest_synth.py<br>ch03_sanitize_synth.py |
| `ch04/` | 4장 세계를 네 파일로 적기 | ch04_draw_synth.py<br>ch04_world_synth.py |
| `ch05/` | 5장 관측 기준점: 시뮬레이션이 출발하는 숫자 | ch05_anchor_synth.py<br>ch05_gap_synth.py |
| `ch06/` | 6장 사건에서 물가까지 | ch06_flow_synth.py<br>ch06_hazard_synth.py |
| `ch07/` | 7장 연준 반응 함수와 첫 인하 | ch07_longrun_synth.py<br>ch07_rule_synth.py |
| `ch08/` | 8장 분포를 믿을 수 있는 폭: 요약·민감도·난수 | ch08_mcerror_synth.py<br>ch08_wquantile_synth.py |
| `ch09/` | 9장 브라우저 안의 간이 엔진 | ch09_mcerr_synth.py<br>ch09_rng_synth.py |
| `ch10/` | 10장 새 발표가 들어오면: 가중치 갱신 | ch10_reweight_synth.py<br>ch10_trigger_synth.py |
| `ch11/` | 11장 그림을 코드로 그리기: 부채꼴·흐름·지도 | ch11_fan_synth.py<br>ch11_graph_synth.py |
| `ch12/` | 12장 과거 사건 되짚기: 날짜 목록에서 반응 표까지 | ch12_boot_synth.py<br>ch12_evret_synth.py |
| `ch13/` | 13장 국면·낙폭·회복·상관·위험 선호 | ch13_episode_synth.py<br>ch13_lookahead_synth.py |
| `ch14/` | 14장 내 보유 종목을 시나리오에 올리기 | ch14_factor_synth.py<br>ch14_parse_synth.py |
| `ch15/` | 15장 대출·은퇴·세후·지역 계산 | ch15_grid_synth.py<br>ch15_loan_synth.py |
| `ch16/` | 16장 봇이라는 규칙: 주문 없는 규칙의 모형 | ch16_band_synth.py<br>ch16_order_synth.py |
| `ch17/` | 17장 시나리오 경로 1,000개: 두꺼운 꼬리·상관·국면 배수 | ch17_fan_synth.py<br>ch17_tail_synth.py |
| `ch18/` | 18장 겨루기와 생산 라인, 비용 | ch18_cost_synth.py<br>ch18_luck_synth.py |
| `ch19/` | 19장 위험 모형 화면과 점수 | ch19_calib_synth.py<br>ch19_weight_synth.py |
| `ch20/` | 20장 봉인 장부: 고치지 못하게 적기 | ch20_chain_synth.py<br>ch20_score_synth.py |
| `ch21/` | 21장 319개월 재연과 점수 읽기 | ch21_noise_synth.py<br>ch21_replay_synth.py |
| `ch22/` | 22장 매일 다시 만들기와 자동 시험 | ch22_asof_synth.py<br>ch22_golden_synth.py |

사이트 소스, 수집 자료, 시험 엔진, 저장 결과는 이 저장소에 들어 있지 않습니다.

## 실행

환경: Python 3.10 이상, numpy, pandas 2.2 이상.

```
pip install -r requirements.txt
python -B ch05/<스크립트 이름>.py
```

모든 숫자는 스크립트 안에서 만든 가상 자료입니다. 실제 성과가 아니며 투자 권유가 아닙니다.

## 라이선스

MIT (LICENSE)
