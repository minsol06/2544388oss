const {
  calculateDiscount,
  isValidEmail,
  formatTaskTitle,
  calculateRetryDelay,
  evaluateRolloutEligibility,
} = require('./shift_left_core');

describe('12주차 Shift-Left 핵심 기능 단위 테스트', () => {
  test('calculateDiscount: 할인율 계산 및 유효성 검증', () => {
    expect(calculateDiscount(10000, 20)).toBe(8000);
    expect(calculateDiscount(199.99, 15)).toBe(169.99);
    expect(calculateDiscount(5000, 0)).toBe(5000);
    expect(() => calculateDiscount(-1, 10)).toThrow();
    expect(() => calculateDiscount(1000, 120)).toThrow();
  });

  test('isValidEmail: 이메일 주소 유효성 검사', () => {
    expect(isValidEmail('minsol06@example.com')).toBe(true);
    expect(isValidEmail('  user.name@domain.co.kr  ')).toBe(true);
    expect(isValidEmail('invalid-email')).toBe(false);
    expect(isValidEmail('')).toBe(false);
    expect(isValidEmail(null)).toBe(false);
  });

  test('formatTaskTitle: 제목 공백 정리 및 말줄임 처리', () => {
    expect(formatTaskTitle('   TDD   Red   Green   Refactor  ')).toBe('TDD Red Green Refactor');
    expect(formatTaskTitle('A'.repeat(50), 10)).toBe('AAAAAAA...');
    expect(() => formatTaskTitle('   ')).toThrow();
    expect(() => formatTaskTitle(123)).toThrow();
  });

  test('calculateRetryDelay: 지수 백오프 및 최대값 제한', () => {
    expect(calculateRetryDelay(1, 100, 5000)).toBe(100);
    expect(calculateRetryDelay(2, 100, 5000)).toBe(200);
    expect(calculateRetryDelay(3, 100, 5000)).toBe(400);
    expect(calculateRetryDelay(10, 100, 1000)).toBe(1000);
    expect(() => calculateRetryDelay(0)).toThrow();
  });

  test('evaluateRolloutEligibility: 롤아웃 비율 기반 대상 여부 판정', () => {
    expect(evaluateRolloutEligibility(5, 10)).toBe(true);
    expect(evaluateRolloutEligibility(10, 10)).toBe(false);
    expect(evaluateRolloutEligibility(0, 0)).toBe(false);
    expect(() => evaluateRolloutEligibility(100, 50)).toThrow();
    expect(() => evaluateRolloutEligibility(10, 150)).toThrow();
  });
});
