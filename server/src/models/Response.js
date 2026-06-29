import mongoose from "mongoose";

const ResponseSchema = new mongoose.Schema({
  sessionId: { type: mongoose.Schema.Types.ObjectId, ref: "Session", required: true },
  questionId: { type: mongoose.Schema.Types.ObjectId, ref: "Question", required: true },
  selectedIndex: { type: Number, required: true },
  isCorrect: { type: Boolean, required: true },
  timeSpentMs: { type: Number, default: 0 },
  ratingBefore: { type: Number },
  ratingAfter: { type: Number },
  skill: { type: String },
  answeredAt: { type: Date, default: Date.now },
});

ResponseSchema.index({ sessionId: 1, answeredAt: 1 });
ResponseSchema.index({ questionId: 1 });
ResponseSchema.index({ skill: 1 });
export default mongoose.model("Response", ResponseSchema);
