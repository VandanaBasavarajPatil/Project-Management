// src/pages/BoardPage.js - Kanban Board Page

import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { DragDropContext, Droppable, Draggable } from 'react-beautiful-dnd';
import apiClient from '../api/client';
import '../components/Board/Board.css';

// Board Column Component
const BoardColumn = ({ column, issues, onDragEnd }) => (
  <Droppable droppableId={column.id.toString()}>
    {(provided, snapshot) => (
      <div
        className={`board-column ${snapshot.isDraggingOver ? 'dragging-over' : ''}`}
        ref={provided.innerRef}
        {...provided.droppableProps}
      >
        <div className="column-header">
          <h3>{column.name}</h3>
          <span className="column-count">{issues.length}</span>
        </div>

        <div className="column-issues">
          {issues.map((issue, index) => (
            <Draggable key={issue.id} draggableId={issue.id.toString()} index={index}>
              {(provided, snapshot) => (
                <Link
                  to={`/issues/${issue.id}`}
                  className={`board-card ${snapshot.isDragging ? 'dragging' : ''}`}
                  ref={provided.innerRef}
                  {...provided.draggableProps}
                  {...provided.dragHandleProps}
                >
                  <div className="card-header">
                    <span className="card-id">#{issue.id}</span>
                    <span className={`priority-badge ${issue.priority?.toLowerCase()}`}>
                      {issue.priority?.charAt(0)}
                    </span>
                  </div>
                  <h4 className="card-title">{issue.title}</h4>
                  <div className="card-footer">
                    {issue.assignee && (
                      <span className="assignee-avatar">
                        {issue.assignee.name?.charAt(0).toUpperCase()}
                      </span>
                    )}
                    {issue.story_points && (
                      <span className="story-points">{issue.story_points}pts</span>
                    )}
                  </div>
                </Link>
              )}
            </Draggable>
          ))}
          {provided.placeholder}
        </div>

        <button className="add-card-btn">+ Add Card</button>
      </div>
    )}
  </Droppable>
);

// Main Board Page Component
const BoardPage = () => {
  const [columns, setColumns] = useState([]);
  const [issues, setIssues] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');

  useEffect(() => {
    fetchBoardData();
  }, []);

  const fetchBoardData = async () => {
    try {
      setLoading(true);
      setError(null);

      // Fetch board configuration
      const configResponse = await apiClient.get('/board/config/');
      setColumns(configResponse.data.columns || []);

      // Fetch issues
      const issuesResponse = await apiClient.get('/issues/');
      setIssues(issuesResponse.data.results || issuesResponse.data);
    } catch (err) {
      console.error('Error fetching board data:', err);
      setError('Failed to load board data');
    } finally {
      setLoading(false);
    }
  };

  const handleDragEnd = async (result) => {
    const { source, destination, draggableId } = result;

    // If dropped outside any droppable
    if (!destination) return;

    // If dropped in same position
    if (
      source.droppableId === destination.droppableId &&
      source.index === destination.index
    ) {
      return;
    }

    try {
      // Update issue status
      const issueId = parseInt(draggableId);
      const newColumnId = parseInt(destination.droppableId);
      const newColumn = columns.find(c => c.id === newColumnId);

      if (newColumn) {
        await apiClient.post('/board/move-issue/', {
          issue_id: issueId,
          new_status: newColumn.name,
        });

        // Update local state
        const updatedIssues = issues.map(i =>
          i.id === issueId ? { ...i, status: newColumn.name } : i
        );
        setIssues(updatedIssues);
      }
    } catch (err) {
      console.error('Error moving issue:', err);
      alert('Failed to move issue');
    }
  };

  if (loading) {
    return (
      <div className="board-page">
        <div className="loading-state">
          <div className="loading-spinner"></div>
          <p>Loading board...</p>
        </div>
      </div>
    );
  }

  // Group issues by status
  const issuesByStatus = {};
  columns.forEach(column => {
    issuesByStatus[column.name] = issues.filter(i => i.status === column.name);
  });

  return (
    <div className="board-page">
      {/* Page Header */}
      <div className="page-header">
        <div className="header-content">
          <h1>Kanban Board</h1>
          <p>Visualize and manage your workflow</p>
        </div>
        <Link to="/issues/new" className="btn btn-primary">
          + New Issue
        </Link>
      </div>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          <span>⚠️</span>
          <p>{error}</p>
          <button onClick={fetchBoardData} className="link">Retry</button>
        </div>
      )}

      {/* Search */}
      <div className="board-search">
        <input
          type="text"
          placeholder="Search issues..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          className="search-input"
        />
        <span className="search-icon">🔍</span>
      </div>

      {/* Board */}
      <DragDropContext onDragEnd={handleDragEnd}>
        <div className="board-container">
          {columns.map(column => (
            <BoardColumn
              key={column.id}
              column={column}
              issues={issuesByStatus[column.name] || []}
              onDragEnd={handleDragEnd}
            />
          ))}
        </div>
      </DragDropContext>

      {/* Board Stats */}
      <div className="board-stats">
        <div className="stat">
          <span className="stat-label">Total Issues</span>
          <span className="stat-value">{issues.length}</span>
        </div>
        {columns.map(column => (
          <div key={column.id} className="stat">
            <span className="stat-label">{column.name}</span>
            <span className="stat-value">{(issuesByStatus[column.name] || []).length}</span>
          </div>
        ))}
      </div>
    </div>
  );
};

export default BoardPage;