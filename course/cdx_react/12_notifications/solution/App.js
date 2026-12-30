function Notification({ message, isRead }) {
  return <div className={isRead ? "" : "not-read"}>{message}</div>;
}

export default function App() {
  return (
    <div>
      <h1>Notifications</h1>
      <Notification message="Fatima commented on your post." isRead={true} />
      <Notification message="It is Dan's birthday!" isRead={false} />
      <Notification message="Rhea has posted a picture." isRead={false} />
    </div>
  );
}
