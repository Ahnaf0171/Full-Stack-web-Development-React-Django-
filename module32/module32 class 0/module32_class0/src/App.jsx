import { useState } from "react";
import { useRef } from "react";

function App() {
  /* use ref hocche mutable mane chnage kora jay r ata normal
  amra kono lekha jodi change korte chai tahole ai useref use
  kore kort pari reload hoy na*/
  const user = useRef();
  const changehtml = () => {
    user.current.innerHTML = "<ol><li>Apple</li><li>Orange</li></ol>";
  };
  /* useref hook er set attribute use kora */
  let images = useRef();
  const flag_handle = () => {
    images.current.src = "https://flagcdn.com/w320/bd.png";
    images.current.setAttribute("height", "100");
    images.current.setAttribute("width", "100");
  };

  /* useref use kore amra akta input kivabe dhorte pari */
  let fname = useRef();
  let lname = useRef();
  const Name = () => {
    let firstName = fname.current.value;
    let lastName = lname.current.value;
    alert(`your name is ${firstName} ${lastName}`);
  };
  /* useref use kore amra akta input kivabe dhorte pari 
  but ami chai 2 ta value kai 1 ta useref a use korte  */
  let father_name,
    mother_name = useRef();
  const person_info = () => {
    alert(
      `Father name is ${father_name.value} and Mother name is ${mother_name.value}`
    );
  };
  /* ami useref use kore css add korbo */
  let color = useRef();
  const color_change = () => {
    color.current.classList.remove("normal_text");
    color.current.classList.add("updated_text");
  };
  /* mutable property using useRef */
  let count = useRef(0);

  const increment = () => {
    count.current = count.current + 1;
    console.log(count.current);
  };

  /* cachesing expensive computaion useref use kore */
  let stored_data = useRef(null);
  let data = useRef();

  const Get_alldata = async () => {
    let response = await fetch("https://jsonplaceholder.typicode.com/todos");
    stored_data.current = await response.json();
  };
  const full_data = () => {
    data.current.innerText = JSON.stringify(stored_data.current);
  };

  /* USestate kivabe kaj kore  */

  const [num, setNum] = useState(0);
  const Increment_n = () => {
    setNum(num + 1);
  };

  /* ummutable oject using usestate */
  let [users, setUser] = useState(
    { name: "Alif", age: 26, city: "dhaka" }
  );
  const Update_user = () => {
    setUser({
       ...users, age:22, city: "malborne"
     })
   }
  return (
    <div>
      <div>
        <div ref={user}>Hello i am user</div>
        <button onClick={changehtml}>Alif</button>
      </div>
      <div>
        <img
          height={400}
          ref={images}
          src="https://placehold.co/600x400/EEE/31343C"
        />
        <button onClick={flag_handle}>flag</button>
      </div>
      <div>
        <input ref={fname} type="text" />
        <br />
        <input ref={lname} type="text" />
        <br />
        <button onClick={Name}>Submit</button>
      </div>
      <div>
        <input ref={(a) => (father_name = a)} type="text"></input>
        <input ref={(b) => (mother_name = b)} type="text"></input>
        <button onClick={person_info}>Info</button>
      </div>
      <div>
        <p className="normal_text" ref={color}>
          This is normal text using custom css file.
        </p>
        <button onClick={color_change}>changecolor</button>
      </div>
      <div>
        <h1>{count.current}</h1>
        <button onClick={increment}>Increment</button>
      </div>
      <div>
        <p ref={data}></p>
        <button onClick={Get_alldata}>Get data</button>
        <button onClick={full_data}>Full data</button>
      </div>
      <div>
        <h1>{num}</h1>
        <button onClick={Increment_n}>Increment</button>
      </div>
      <div>
        <h3>{users.name}</h3>
        <h3>{users.age}</h3>
        <h3>{users.city}</h3>
        <button
          onClick={Update_user}>Update</button>
      </div>
    </div>
  );
}

export default App;
