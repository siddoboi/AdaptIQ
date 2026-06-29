import mongoose from "mongoose";

const QuestionSchema = new mongoose.Schema({
  text: { type: String, required: true },
  options: { type: [String], required: true },
  correctIndex: { type: Number, required: true },
  type: { type: String, enum: ["mcq", "truefalse"], default: "mcq" },
  year: { type: Number, min: 1, max: 4 },
  subject: { type: String },
  skill: { type: String },
  seedDifficulty: { type: String, enum: ["easy", "medium", "hard"] },
  rating: { type: Number, default: 1200 },
  timesAnswered: { type: Number, default: 0 },
  verified: { type: Boolean, default: false },
  createdAt: { type: Date, default: Date.now },
});

QuestionSchema.index({ year: 1, subject: 1, rating: 1 });
QuestionSchema.index({ verified: 1 });
export default mongoose.model("Question", QuestionSchema);
