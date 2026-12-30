import { useState } from "react";

function ZoomableImage({ imageURL, zoomFactor }) {
  const [isZoomed, setIsZoomed] = useState(false);

  return (
    <img
      tabIndex="0"
      src={imageURL}
      alt="A painting"
      style={{ width: isZoomed ? `${zoomFactor * 100}%` : "100%" }}
      onFocus={() => setIsZoomed(true)}
      onBlur={() => setIsZoomed(false)}
    />
  );
}

export default function App() {
  return <ZoomableImage imageURL="https://example.com/painting.jpg" zoomFactor={3} />;
}
