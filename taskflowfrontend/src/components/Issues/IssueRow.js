// src/components/Issues/IssueRow.js - Issue List Row Component

import React from 'react';
import { Link } from 'react-router-dom';
import Avatar from '../Common/Avatar';
import Badge from '../Common/Badge';
import '../Issues/Issues.css';

const IssueRow = ({
  id,
  key,
  title,
  type,
  status,
  priority,
  assignee,
  createdBy,
  createdAt,
  updatedAt,
}) => {
  const getPriorityColor = (p) => {
    const colors = {
      low: '#38A169',
      medium: '#F59E0B',
      high: '#ED8936',
      critical: '#EF4444',
    };
    return colors[p] || '#6B7280';
  };

  return (
    <tr className="issue-row">
      <td className="issue-key">
        <Link to={`/issues/${id}`} className="issue-link">
          {key}
        </Link>
      </td>
      <td className="issue-title">
        <Link to={`/issues/${id}`} className="issue-title-link">
          {title}
        </Link>
      </td>
      <td className="issue-type">
        <Badge variant="secondary">{type}</Badge>
      </td>
      <td className="issue-status">
        <Badge variant="info">{status}</Badge>
      </td>
      <td className="issue-priority">
        <span
          className="priority-badge"
          style={{ backgroundColor: getPriorityColor(priority) }}
        >
          {priority}
        </span>
      </td>
      <td className="issue-assignee">
        {assignee ? (
          <Avatar name={assignee.name} size="sm" />
        ) : (
          <span className="unassigned">Unassigned</span>
        )}
      </td>
      <td className="issue-date">{new Date(updatedAt).toLocaleDateString()}</td>
    </tr>
  );
};

export default IssueRow;