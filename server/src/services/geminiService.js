// Gemini generation + verification. SERVER-SIDE ONLY. Never ship the key to the client.
import { GoogleGenerativeAI } from "@google/generative-ai";

const genAI = new GoogleGenerativeAI(process.env.GEMINI_API_KEY);

// TODO (Phase 9): generate N questions per skill with a seedDifficulty label.
export async function generateQuestions(/* subject, skill, difficulty, n */) {
  throw new Error("Phase 9: implement generation.");
}

// TODO (Phase 9): re-solve a generated question; return true only if model agrees with key.
export async function verifyAnswer(/* question */) {
  throw new Error("Phase 9: implement verification.");
}
