import React from "react";
import Name1 from "./components/Name1";
import UserGreetings from "./components/UserGreetings";

function App() {
  /*const [user] = React.useState({
    isLogin: true,
    name: "Jashim",
    age: 25,
    post: "full stack web developer",
  });*/

  return (
    <div>
      {/*<h1>Hello React</h1>
      {user?.isLogin ? (
        <div>
          {user.age > 18 && (
            <Name1 name={user.name} age={user.age} post={user.post} />
          )}
        </div>
      ) : (
        <h1>Please login</h1>
      )}*/}
      {/* invoking UserGreetings components  immidiate invoke function 
      k call kora lage automatic define hoye jay*/}

      <UserGreetings
        user={{
          isLoggedin: true,
          name: "fahim",
          role: "student",
          isActive: true,
        }}
      />
    </div>
  );
}

export default App;
