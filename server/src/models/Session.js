import mongoose from "mongoose";

const SessionSchema = new mongoose.Schema({
  displayName: { type: String, default: null },
  year: { type: Number, min: 1, max: 4 },
  subject: { type: String },
  currentRating: { type: Number, default: 1200 },
  status: { type: String, enum: ["active", "finished"], default: "active" },
  role: { type: String, enum: ["student", "instructor"], default: "student" },
  startedAt: { type: Date, default: Date.now },
  finishedAt: { type: Date, default: null },
});

SessionSchema.index({ status: 1 });
export default mongoose.model("Session", SessionSchema);
