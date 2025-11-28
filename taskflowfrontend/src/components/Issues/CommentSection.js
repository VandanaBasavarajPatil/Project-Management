// src/components/Issues/CommentSection.js - Issue Comments Component

import React, { useState } from 'react';
import Avatar from '../Common/Avatar';
import '../Issues/Issues.css';

const CommentSection = ({ comments, onAddComment, loading = false }) => {
  const [newComment, setNewComment] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (newComment.trim()) {
      onAddComment(newComment);
      setNewComment('');
    }
  };

  return (
    <div className="comment-section">
      <h3 className="comment-title">Comments ({comments?.length || 0})</h3>

      {/* Comments List */}
      <div className="comments-list">
        {comments && comments.length > 0 ? (
          comments.map((comment) => (
            <div key={comment.id} className="comment-item">
              <div className="comment-header">
                <Avatar
                  name={comment.author.name}
                  image={comment.author.avatar}
                  size="sm"
                />
                <div className="comment-meta">
                  <strong className="comment-author">{comment.author.name}</strong>
                  <span className="comment-date">
                    {new Date(comment.created_at).toLocaleDateString()}
                  </span>
                </div>
              </div>
              <div className="comment-body">
                <p>{comment.content}</p>
              </div>
            </div>
          ))
        ) : (
          <div className="empty-comments">
            <p>No comments yet</p>
          </div>
        )}
      </div>

      {/* Add Comment Form */}
      <form onSubmit={handleSubmit} className="comment-form">
        <div className="comment-input-wrapper">
          <textarea
            value={newComment}
            onChange={(e) => setNewComment(e.target.value)}
            placeholder="Add a comment..."
            className="comment-input"
            rows="3"
            disabled={loading}
          />
        </div>
        <button
          type="submit"
          disabled={loading || !newComment.trim()}
          className="btn btn-primary btn-sm"
        >
          {loading ? 'Posting...' : 'Post Comment'}
        </button>
      </form>
    </div>
  );
};

export default CommentSection;