// JS port of pipeline/src/elo.py — keep the math IDENTICAL.
const DEFAULT_RATING = 1200;
const K = 32;

export function expectedScore(sRating, qRating) {
  return 1 / (1 + Math.pow(10, (qRating - sRating) / 400));
}

export function update(sRating, qRating, correct, k = K) {
  const exp = expectedScore(sRating, qRating);
  return {
    sNew: sRating + k * (correct - exp),
    qNew: qRating + k * (exp - correct),
  };
}

// candidates: [{ _id, rating }]; bias upward to target ~70% success.
export function selectNext(studentRating, candidates, bias = 30) {
  const target = studentRating + bias;
  return candidates.reduce((best, q) =>
    Math.abs(q.rating - target) < Math.abs(best.rating - target) ? q : best
  );
}

export { DEFAULT_RATING, K };
