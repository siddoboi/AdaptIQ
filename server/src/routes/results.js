import { Router } from "express";
// TODO (Phase 10): return a session's responses + computed chart data.
const router = Router();

router.get("/:sessionId", async (req, res) => {
  res.status(501).json({ error: "Phase 10: not implemented" });
});

export default router;
