import React from 'react';

const child = (props) => {
    /* props akhane akta objecthishebe ase */
    /* (props) na diye {name, age} o use o kora jete pare */
    return (
        <div>
            <h1>Hello, {props.name }</h1>
            <p>You are {props.age} years old</p>
        </div>
    );
};

export default child;