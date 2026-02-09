import React, { useState } from 'react';
import { Todo } from '../../types';
import { apiService } from '../../services/api';

interface TodoItemProps {
  todo: Todo;
  onUpdate: (updatedTodo: Todo) => void;
  onDelete: (id: string) => void;
  onToggleComplete: (updatedTodo: Todo) => void;
}

const TodoItem: React.FC<TodoItemProps> = ({ todo, onUpdate, onDelete, onToggleComplete }) => {
  const [isEditing, setIsEditing] = useState(false);
  const [editText, setEditText] = useState(todo.title);
  const [editDescription, setEditDescription] = useState(todo.description || '');
  const [loading, setLoading] = useState(false);

  const handleSave = async () => {
    setLoading(true);
    try {
      const updatedTodo = await apiService.updateTodo(todo.id, {
        title: editText,
        description: editDescription,
        completed: todo.completed
      });
      onUpdate(updatedTodo.todo);
      setIsEditing(false);
    } catch (error) {
      console.error('Error updating todo:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleToggleComplete = async () => {
    try {
      const toggledTodo = await apiService.toggleTodoCompletion(todo.id);
      onToggleComplete(toggledTodo.todo);
    } catch (error) {
      console.error('Error toggling todo completion:', error);
    }
  };

  const handleDelete = async () => {
    try {
      await apiService.deleteTodo(todo.id);
      onDelete(todo.id);
    } catch (error) {
      console.error('Error deleting todo:', error);
    }
  };

  return (
    <li className="p-4 border-b border-gray-200 sm:flex sm:items-start sm:justify-between sm:space-x-4">
      <div className="flex items-start space-x-3">
        <div className="flex items-center h-5 pt-0.5">
          <input
            type="checkbox"
            checked={todo.completed}
            onChange={handleToggleComplete}
            className="focus:ring-blue-500 h-4 w-4 text-blue-600 border-gray-300 rounded"
          />
        </div>
        <div className="flex-1 min-w-0">
          {isEditing ? (
            <div className="space-y-2">
              <input
                type="text"
                value={editText}
                onChange={(e) => setEditText(e.target.value)}
                className="w-full px-2 py-1 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                autoFocus
              />
              <textarea
                value={editDescription}
                onChange={(e) => setEditDescription(e.target.value)}
                className="w-full px-2 py-1 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                rows={2}
              />
              <div className="flex flex-wrap gap-2 mt-2">
                <button
                  onClick={handleSave}
                  disabled={loading}
                  className={`px-3 py-1 rounded-md text-sm ${
                    loading
                      ? 'bg-gray-400 cursor-not-allowed'
                      : 'bg-green-600 hover:bg-green-700 text-white'
                  }`}
                >
                  {loading ? 'Saving...' : 'Save'}
                </button>
                <button
                  onClick={() => setIsEditing(false)}
                  className="px-3 py-1 bg-gray-200 hover:bg-gray-300 rounded-md text-sm"
                >
                  Cancel
                </button>
              </div>
            </div>
          ) : (
            <div>
              <p className={`${todo.completed ? 'line-through text-gray-500' : 'text-gray-900'} break-words`}>
                {todo.title}
              </p>
              {todo.description && (
                <p className="text-sm text-gray-500 mt-1 break-words">{todo.description}</p>
              )}
              <p className="text-xs text-gray-400 mt-1">
                {new Date(todo.created_at).toLocaleDateString()}
              </p>
            </div>
          )}
        </div>
      </div>
      <div className="mt-3 sm:mt-0 sm:flex-shrink-0 flex justify-end space-x-2">
        {!isEditing && (
          <>
            <button
              onClick={() => setIsEditing(true)}
              className="inline-flex items-center px-2.5 py-0.5 border border-transparent text-xs font-medium rounded text-blue-700 bg-blue-100 hover:bg-blue-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 whitespace-nowrap"
            >
              Edit
            </button>
            <button
              onClick={handleDelete}
              className="inline-flex items-center px-2.5 py-0.5 border border-transparent text-xs font-medium rounded text-red-700 bg-red-100 hover:bg-red-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 whitespace-nowrap"
            >
              Delete
            </button>
          </>
        )}
      </div>
    </li>
  );
};

export default TodoItem;