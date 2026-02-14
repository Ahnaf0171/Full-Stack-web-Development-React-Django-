import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

function Users() {
  const [users, setUsers] = useState([]);

  useEffect(() => {
    /* code run hoyar sathe sathe ata call hoye jay.
    trpr abr run hoy jokhn dependency array er value chnage hoy tokhn */
    fetch("https://jsonplaceholder.typicode.com/users")
      .then((res) => res.json())
      .then((data) => setUsers(data))
      .catch((err) => console.log(err));
  }, []);

  return (
    <div className="container mt-5">
      <h2>Users</h2>
      {users?.map((user) => (
        <Link to={`/user/${user.id}`} key={user.id}>
          <li className="list-group-item">
            {user.name} ----{user.email}
          </li>
        </Link>
      ))}
    </div>
  );
}

export default Users;
