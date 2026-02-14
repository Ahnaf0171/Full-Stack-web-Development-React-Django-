import React from "react";

export default function UserGreetings({ user }) {
  return (
    <div>
      <h1>
        {user.isLoggedin ? `Welcome back, ${user.name}!` : `Welcome, guest!`}
      </h1>
      /* ai function tar nam hocche immidately invked fuction expression */
      {(() => {
        if (!user.isLoggedin) return null;
        if (user.role === "student") {
          return <p> hope your studies are going well</p>;
        }
        if (user.role === "mentor") {
          return <p>thank you for helping student success</p>;
        }
        return <p> Enjoy your time.</p>;
      })()}
      {user.isActive && <p>Status: active</p>}
    </div>
  );
}
