import { Routes, Route } from "react-router-dom";
import Landing from "./pages/Landing.jsx";
import Select from "./pages/Select.jsx";
import Quiz from "./pages/Quiz.jsx";
import Results from "./pages/Results.jsx";

export default function App() {
  return (
    <div className="min-h-screen">
      <div className="h-1.5 bg-crimson w-full" />  {/* brand strip from Design Brief */}
      <Routes>
        <Route path="/" element={<Landing />} />
        <Route path="/select" element={<Select />} />
        <Route path="/quiz" element={<Quiz />} />
        <Route path="/results/:sessionId" element={<Results />} />
      </Routes>
    </div>
  );
}
