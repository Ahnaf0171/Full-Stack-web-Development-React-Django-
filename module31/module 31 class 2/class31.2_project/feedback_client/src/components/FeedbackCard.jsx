import React from 'react'

function FeedbackCard({ name, feedback }) {
  return (
    <div className='card'>
      <div className='card-body'>
        <h5 className='card-title'>{name}</h5>
        <p className='card-text'>{feedback}</p>
      </div>
    </div>
  )
}

export default FeedbackCard
