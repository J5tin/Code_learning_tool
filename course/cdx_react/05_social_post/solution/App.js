import { useState } from "react";

function LikeButton() {
  const [likes, setLikes] = useState(0);
  return <button onClick={() => setLikes(likes + 1)}>Likes: {likes}</button>;
}

function Post() {
  return (
    <div className="post">
      <p>Mei the otter</p>
      <LikeButton />
    </div>
  );
}

export default function App() {
  return (
    <div>
      <Post />
      <Post />
    </div>
  );
}
