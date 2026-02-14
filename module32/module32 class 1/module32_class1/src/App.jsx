import { useMemo, useState } from "react";
import { useRef } from "react";
import "./App.css";

function ExpensiveComponent({ a, b }) {
  const result = useMemo(() => {
    console.log("Expensive Component rendered");
    let sum = 0;
    for (let i = 0; i < 1000000; i++) {
      sum += i * a * b;
    }
    return sum;
  }, [a, b]);
  return <div>"Sum:"{result}</div>;
}

function App() {
  const head_ref = useRef(null);
  const showAlert = () => {
    alert(`Inner Text: ${head_ref.current.innerText}`);
    alert(`Inner HTML: ${head_ref.current.innerHTML}`);
  };
  const divref = useRef();
  const checkAttribute = () => {
    const titles = divref.current.getAttribute("title");
    alert(`title : ${titles}`);
    divref.current.setAttribute("title", "now i am changed");
  };
  const inputref = useRef();
  const handleinput = () => {
    console.log(inputref.current.value);
  };
  const boxref = useRef();
  const toggle = () => {
    boxref.current.classList.toggle("highlight");
  };
  const [value, setValue] = useState(0); /*immutable store */

  const adding = () => {
    setValue(value + 1);
  };
  const addingref = useRef(0); /*mutable store */
  const addref = () => {
    addingref.current++;
    alert(addingref.current);
  };

  const [user, setUser] = useState({
    name: "Abdullah Ahnaf",
    age: 26,
    email: "ahnaf@example.com",
  });

  const updateUser = () => {
    setUser({
      ...user,
      age: user.age + 1,
    }); /*akahane ...user ata javascript er spread operator */
  };
  const [tasks, setTasks] = useState(["Task 1"]);

  const addTask = () => {
    setTasks([...tasks, `Task ${tasks.length + 1}`]);
  };

  const [num1, setnum1] = useState(5);
  const [num2, setNum2] = useState(10);

  const [otherstate, setOtherState] = useState(false);

  return (
    <div>
      <h1 ref={head_ref}>
        Hello i am <strong>Abdullah Ahnaf</strong>
      </h1>
      <button onClick={showAlert}>Click me</button>
      <p>----------------------------------------------</p>
      <div ref={divref} title="this is tooltip">
        Hover me
      </div>
      <button onClick={checkAttribute}>check attribute</button>
      <p>----------------------------------------------</p>
      <div>
        <input ref={inputref} type="text" placeholder="enter something" />
        <button onClick={handleinput}>show input</button>
      </div>
      <p>----------------------------------------------</p>
      <div ref={boxref} className="Box">
        <h3> i am a box</h3>
      </div>
      <button onClick={toggle}>toggle</button>
      <h1>count: {value}</h1>
      <button onClick={adding}>Add</button>
      <p>----------------------------------------------</p>
      <button onClick={addref}>Adding</button>
      <p>----------------------------------------------</p>
      <h4>Name: {user.name}</h4>
      <h4>Age: {user.age}</h4>
      <h4>Email: {user.email}</h4>
      <button onClick={updateUser}>Update User</button>
      <p>----------------------------------------------</p>
      <div>
        {tasks.map((task, index) => (
          <p key={index}>{task}</p>
        ))}
        <button onClick={addTask}>Add Task</button>
      </div>
      <p>----------------------------------------------</p>
      <div>
        <ExpensiveComponent a={num1} b={num2} />
        <button
          onClick={() => {
            setnum1(num1 + 1);
          }}
        >
          increment
        </button>
        <button
          onClick={() => {
            setOtherState(!otherstate);
          }}
        >
          toggle
        </button>
      </div>
    </div>
  );
}

export default App;
