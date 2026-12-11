function calculateDiscount(price, discountRate) {
  if (typeof price !== 'number' || Number.isNaN(price) || price < 0) {
    throw new Error('Price must be a non-negative number');
  }
  if (typeof discountRate !== 'number' || discountRate < 0 || discountRate > 100) {
    throw new Error('Discount rate must be between 0 and 100');
  }
  const discounted = price * (1 - discountRate / 100);
  return Math.round(discounted * 100) / 100;
}

function isValidEmail(email) {
  if (typeof email !== 'string') {
    return false;
  }
  const trimmed = email.trim();
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(trimmed);
}

function formatTaskTitle(rawTitle, maxLength = 40) {
  if (typeof rawTitle !== 'string') {
    throw new Error('Title must be a string');
  }
  const normalized = rawTitle.trim().replace(/\s+/g, ' ');
  if (!normalized) {
    throw new Error('Title cannot be empty');
  }
  if (normalized.length <= maxLength) {
    return normalized;
  }
  return `${normalized.slice(0, Math.max(1, maxLength - 3))}...`;
}

function calculateRetryDelay(attempt, baseMs = 100, maxMs = 5000) {
  if (!Number.isInteger(attempt) || attempt < 1) {
    throw new Error('Attempt must be a positive integer');
  }
  const delay = baseMs * 2 ** (attempt - 1);
  return Math.min(delay, maxMs);
}

function evaluateRolloutEligibility(userBucket, rolloutPercent) {
  if (!Number.isInteger(userBucket) || userBucket < 0 || userBucket > 99) {
    throw new Error('User bucket must be an integer between 0 and 99');
  }
  if (typeof rolloutPercent !== 'number' || rolloutPercent < 0 || rolloutPercent > 100) {
    throw new Error('Rollout percent must be between 0 and 100');
  }
  return userBucket < rolloutPercent;
}

module.exports = {
  calculateDiscount,
  isValidEmail,
  formatTaskTitle,
  calculateRetryDelay,
  evaluateRolloutEligibility,
};
