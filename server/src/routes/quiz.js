import { Router } from "express";
// TODO (Phase 10): implement /start, /answer, /finish using Question, Response, eloService.
const router = Router();

router.post("/start", async (req, res) => {
  res.status(501).json({ error: "Phase 10: not implemented" });
});

router.post("/answer", async (req, res) => {
  // record response -> update student + question ratings -> select next nearest-rated verified question
  res.status(501).json({ error: "Phase 10: not implemented" });
});

router.post("/finish", async (req, res) => {
  res.status(501).json({ error: "Phase 10: not implemented" });
});

export default router;
