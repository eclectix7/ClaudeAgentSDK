"""
Task Management Tool for Trip Planning Agent

This module provides SQLite-based task management functionality for organizing
trip planning activities. It supports creating, listing, updating, and completing
tasks with priorities and due dates.
"""

import aiosqlite
from typing import Dict, List, Optional
from datetime import datetime
import os


# Default database path
DEFAULT_DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    'data',
    'trip_tasks.db'
)

# Valid status values
TASK_STATUS = {
    'PENDING': 'pending',
    'IN_PROGRESS': 'in_progress',
    'COMPLETED': 'completed'
}

# Valid priority values
TASK_PRIORITY = {
    'LOW': 'low',
    'MEDIUM': 'medium',
    'HIGH': 'high'
}


class TaskManager:
    """
    SQLite-based task manager for trip planning activities.

    This class provides async methods for creating, reading, updating,
    and deleting trip planning tasks stored in a SQLite database.
    """

    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        """
        Initialize TaskManager with database path.

        Args:
            db_path: Path to SQLite database file (default: data/trip_tasks.db)
        """
        self.db_path = db_path
        self._ensure_data_directory()

    def _ensure_data_directory(self):
        """
        Ensure the data directory exists for the database file.
        """
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir, exist_ok=True)

    async def initialize_database(self):
        """
        Initialize the database schema if it doesn't exist.

        Creates the trip_tasks table with all necessary columns.
        """
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS trip_tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    status TEXT NOT NULL DEFAULT 'pending',
                    priority TEXT DEFAULT 'medium',
                    due_date TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    completed_at TEXT
                )
            """)
            await db.commit()

    async def create_task(
        self,
        title: str,
        description: Optional[str] = None,
        priority: str = 'medium',
        due_date: Optional[str] = None
    ) -> int:
        """
        Create a new trip planning task.

        Args:
            title: Task title (required)
            description: Detailed task description
            priority: Task priority ('low', 'medium', 'high')
            due_date: Due date in ISO format (YYYY-MM-DD)

        Returns:
            ID of the newly created task

        Raises:
            ValueError: If invalid priority value
            Exception: If database operation fails
        """
        # Validate priority
        if priority not in TASK_PRIORITY.values():
            raise ValueError(
                f"Invalid priority '{priority}'. "
                f"Must be one of: {', '.join(TASK_PRIORITY.values())}"
            )

        # Get current timestamp
        now = datetime.utcnow().isoformat()

        try:
            async with aiosqlite.connect(self.db_path) as db:
                cursor = await db.execute(
                    """
                    INSERT INTO trip_tasks
                    (title, description, status, priority, due_date, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (title, description, TASK_STATUS['PENDING'], priority, due_date, now, now)
                )
                await db.commit()
                task_id = cursor.lastrowid
                print(f"Created task #{task_id}: {title}")
                return task_id

        except Exception as error:
            print(f"Error creating task: {error}")
            raise

    async def list_tasks(self, status: Optional[str] = None) -> List[Dict]:
        """
        List all tasks, optionally filtered by status.

        Args:
            status: Optional status filter ('pending', 'in_progress', 'completed')

        Returns:
            List of task dictionaries

        Raises:
            ValueError: If invalid status value
            Exception: If database operation fails
        """
        # Validate status if provided
        if status and status not in TASK_STATUS.values():
            raise ValueError(
                f"Invalid status '{status}'. "
                f"Must be one of: {', '.join(TASK_STATUS.values())}"
            )

        try:
            async with aiosqlite.connect(self.db_path) as db:
                db.row_factory = aiosqlite.Row

                if status:
                    cursor = await db.execute(
                        "SELECT * FROM trip_tasks WHERE status = ? ORDER BY created_at DESC",
                        (status,)
                    )
                else:
                    cursor = await db.execute(
                        "SELECT * FROM trip_tasks ORDER BY created_at DESC"
                    )

                rows = await cursor.fetchall()
                tasks = [dict(row) for row in rows]
                return tasks

        except Exception as error:
            print(f"Error listing tasks: {error}")
            raise

    async def get_task(self, task_id: int) -> Optional[Dict]:
        """
        Get a single task by ID.

        Args:
            task_id: Task ID

        Returns:
            Task dictionary or None if not found

        Raises:
            Exception: If database operation fails
        """
        try:
            async with aiosqlite.connect(self.db_path) as db:
                db.row_factory = aiosqlite.Row
                cursor = await db.execute(
                    "SELECT * FROM trip_tasks WHERE id = ?",
                    (task_id,)
                )
                row = await cursor.fetchone()
                return dict(row) if row else None

        except Exception as error:
            print(f"Error fetching task #{task_id}: {error}")
            raise

    async def update_task(self, task_id: int, **kwargs) -> bool:
        """
        Update task fields.

        Args:
            task_id: Task ID to update
            **kwargs: Fields to update (title, description, status, priority, due_date)

        Returns:
            True if task was updated, False if not found

        Raises:
            ValueError: If invalid field values
            Exception: If database operation fails
        """
        # Validate allowed fields
        allowed_fields = {'title', 'description', 'status', 'priority', 'due_date'}
        invalid_fields = set(kwargs.keys()) - allowed_fields
        if invalid_fields:
            raise ValueError(f"Invalid fields: {', '.join(invalid_fields)}")

        # Validate status if provided
        if 'status' in kwargs and kwargs['status'] not in TASK_STATUS.values():
            raise ValueError(
                f"Invalid status '{kwargs['status']}'. "
                f"Must be one of: {', '.join(TASK_STATUS.values())}"
            )

        # Validate priority if provided
        if 'priority' in kwargs and kwargs['priority'] not in TASK_PRIORITY.values():
            raise ValueError(
                f"Invalid priority '{kwargs['priority']}'. "
                f"Must be one of: {', '.join(TASK_PRIORITY.values())}"
            )

        if not kwargs:
            return False  # Nothing to update

        try:
            # Build UPDATE query dynamically
            set_clauses = [f"{field} = ?" for field in kwargs.keys()]
            set_clauses.append("updated_at = ?")

            values = list(kwargs.values())
            values.append(datetime.utcnow().isoformat())
            values.append(task_id)

            query = f"""
                UPDATE trip_tasks
                SET {', '.join(set_clauses)}
                WHERE id = ?
            """

            async with aiosqlite.connect(self.db_path) as db:
                cursor = await db.execute(query, values)
                await db.commit()

                if cursor.rowcount > 0:
                    print(f"Updated task #{task_id}")
                    return True
                else:
                    print(f"Task #{task_id} not found")
                    return False

        except Exception as error:
            print(f"Error updating task #{task_id}: {error}")
            raise

    async def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as completed.

        Args:
            task_id: Task ID to mark complete

        Returns:
            True if task was marked complete, False if not found

        Raises:
            Exception: If database operation fails
        """
        try:
            now = datetime.utcnow().isoformat()

            async with aiosqlite.connect(self.db_path) as db:
                cursor = await db.execute(
                    """
                    UPDATE trip_tasks
                    SET status = ?, completed_at = ?, updated_at = ?
                    WHERE id = ?
                    """,
                    (TASK_STATUS['COMPLETED'], now, now, task_id)
                )
                await db.commit()

                if cursor.rowcount > 0:
                    print(f"Marked task #{task_id} as completed")
                    return True
                else:
                    print(f"Task #{task_id} not found")
                    return False

        except Exception as error:
            print(f"Error marking task #{task_id} complete: {error}")
            raise

    async def delete_task(self, task_id: int) -> bool:
        """
        Delete a task.

        Note: Per user's global rules, DELETE operations should implement
        confirmation before execution. This should be handled at the UI level.

        Args:
            task_id: Task ID to delete

        Returns:
            True if task was deleted, False if not found

        Raises:
            Exception: If database operation fails
        """
        try:
            async with aiosqlite.connect(self.db_path) as db:
                cursor = await db.execute(
                    "DELETE FROM trip_tasks WHERE id = ?",
                    (task_id,)
                )
                await db.commit()

                if cursor.rowcount > 0:
                    print(f"Deleted task #{task_id}")
                    return True
                else:
                    print(f"Task #{task_id} not found")
                    return False

        except Exception as error:
            print(f"Error deleting task #{task_id}: {error}")
            raise

    async def get_task_count(self) -> Dict[str, int]:
        """
        Get count of tasks by status.

        Returns:
            Dictionary with status counts
        """
        try:
            async with aiosqlite.connect(self.db_path) as db:
                cursor = await db.execute(
                    "SELECT status, COUNT(*) as count FROM trip_tasks GROUP BY status"
                )
                rows = await cursor.fetchall()

                counts = {status: 0 for status in TASK_STATUS.values()}
                for row in rows:
                    counts[row[0]] = row[1]

                counts['total'] = sum(counts.values())
                return counts

        except Exception as error:
            print(f"Error getting task count: {error}")
            raise
