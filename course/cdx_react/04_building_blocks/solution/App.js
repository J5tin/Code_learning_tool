import { useState } from "react";

function LikeButton() {
  const [likes, setLikes] = useState(0);
  return <button onClick={() => setLikes(likes + 1)}>Likes: {likes}</button>;
}

function FollowButton() {
  const [following, setFollowing] = useState(false);
  return <button onClick={() => setFollowing(!following)}>{following ? "Following" : "Follow"}</button>;
}

function Post() {
  return (
    <div className="post">
      <p>Hip the hippo</p>
      <FollowButton />
      <LikeButton />
    </div>
  );
}

export default function App() {
  return <Post />;
}
