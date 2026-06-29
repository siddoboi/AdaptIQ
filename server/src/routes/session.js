import { Router } from "express";
import Session from "../models/Session.js";

const router = Router();

router.post("/", async (req, res) => {
  const { displayName = null } = req.body || {};
  const session = await Session.create({ displayName });
  res.json({ sessionId: session._id });
});

export default router;
