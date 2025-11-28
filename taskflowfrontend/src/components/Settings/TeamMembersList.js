// src/components/Settings/TeamMembersList.js - Team Members Management

import React from 'react';
import Avatar from '../Common/Avatar';
import Button from '../Common/Button';
import '../Settings/Settings.css';

const TeamMembersList = ({
  members,
  onRemove,
  onChangeRole,
  loading = false,
}) => {
  const getRoleColor = (role) => {
    const colors = {
      admin: '#EF4444',
      project_lead: '#3182CE',
      developer: '#38A169',
      viewer: '#F59E0B',
    };
    return colors[role] || '#6B7280';
  };

  return (
    <div className="team-members">
      <h3 className="members-title">Team Members</h3>

      {members && members.length > 0 ? (
        <div className="members-table">
          <table>
            <thead>
              <tr>
                <th>Name</th>
                <th>Email</th>
                <th>Role</th>
                <th>Joined</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {members.map((member) => (
                <tr key={member.id} className="member-row">
                  <td className="member-name">
                    <div className="member-info">
                      <Avatar
                        name={member.name}
                        image={member.avatar}
                        size="sm"
                      />
                      <span>{member.name}</span>
                    </div>
                  </td>
                  <td className="member-email">{member.email}</td>
                  <td className="member-role">
                    <select
                      value={member.role}
                      onChange={(e) => onChangeRole(member.id, e.target.value)}
                      className="role-select"
                      disabled={loading}
                    >
                      <option value="admin">Admin</option>
                      <option value="project_lead">Project Lead</option>
                      <option value="developer">Developer</option>
                      <option value="viewer">Viewer</option>
                    </select>
                  </td>
                  <td className="member-joined">
                    {new Date(member.joined_at).toLocaleDateString()}
                  </td>
                  <td className="member-actions">
                    <Button
                      onClick={() => onRemove(member.id)}
                      className="btn btn-danger btn-sm"
                      disabled={loading}
                    >
                      Remove
                    </Button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <div className="empty-members">
          <p>No team members yet</p>
        </div>
      )}
    </div>
  );
};

export default TeamMembersList;