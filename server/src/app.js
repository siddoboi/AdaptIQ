import express from "express";
import cors from "cors";
import dotenv from "dotenv";
import { connectDB } from "./config/db.js";
import sessionRoutes from "./routes/session.js";
import quizRoutes from "./routes/quiz.js";
import resultsRoutes from "./routes/results.js";

dotenv.config();

const app = express();
app.use(cors({ origin: process.env.CLIENT_ORIGIN || "*" }));
app.use(express.json());

app.get("/health", (req, res) => res.json({ ok: true }));
app.use("/session", sessionRoutes);
app.use("/quiz", quizRoutes);
app.use("/results", resultsRoutes);

const PORT = process.env.PORT || 4000;

async function start() {
  if (process.env.MONGODB_URI) {
    await connectDB();
  } else {
    console.warn("MONGODB_URI not set — starting without DB (health check only).");
  }
  app.listen(PORT, () => console.log(`API on http://localhost:${PORT}`));
}

start();
