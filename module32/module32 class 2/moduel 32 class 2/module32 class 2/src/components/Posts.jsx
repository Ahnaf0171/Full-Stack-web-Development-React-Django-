import React, { useEffect, useState } from "react";

function Posts() {
  const [posts, setPosts] = useState([]);
  const [toggle, setToggle] = useState(false);

  const fetchPosts = async () => {
    try {
      const response = await fetch(
        "https://jsonplaceholder.typicode.com/posts",
      );
      const data = await response.json();
      console.log(data);
      setPosts(data);
    } catch (error) {
      console.log("Error fetching posts:", error);
    }
  };

  useEffect(() => {
    fetchPosts();
  }, [toggle]);

  return (
    <div className="container mt-5">
      <h2 className="text-center mb-4">Posts:</h2>
      {/* amra akahne postser por ? use kori cause jodi null thake tahole error
      dibe na */}
      {posts?.map((post) => (
        <div className="card text-bg-primary mb-3" key={post.id}>
          <div className="card-header">{post?.title}</div>
          <div className="card-body">
            <p className="card-text">{post?.body}</p>
          </div>
        </div>
      ))}
      <button className="btn btn-primary" onClick={() => setToggle(!toggle)}>
        toggle
      </button>
    </div>
  );
}

export default Posts;
