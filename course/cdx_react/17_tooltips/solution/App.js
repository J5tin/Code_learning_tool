import { useState } from "react";

export default function App() {
  const [showTooltip, setShowTooltip] = useState(false);

  return (
    <div
      className="target"
      onMouseOver={() => setShowTooltip(true)}
      onMouseLeave={() => setShowTooltip(false)}
    >
      Hover over me
      {showTooltip && <div className="tooltip">This is a tooltip</div>}
    </div>
  );
}
