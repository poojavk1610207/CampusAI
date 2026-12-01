
import React, { useEffect, useState } from 'react';
import client from '../api/client';

export default function ClassroomManager() {
  const [classrooms, setClassrooms] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchRooms = async () => {
      try {
        setError('');
        const res = await client.get('/classrooms/');
        setClassrooms(res.data);
      } catch (err) {
        setError(
          err.response?.data?.detail ||
          'Unable to load classrooms. Check the backend connection.'
        );
      } finally {
        setLoading(false);
      }
    };

    fetchRooms();
  }, []);

  const statusStyle = (status) => {
    if (status === 'AVAILABLE') {
      return 'bg-emerald-100 text-emerald-700';
    }

    if (status === 'OCCUPIED') {
      return 'bg-amber-100 text-amber-700';
    }

    return 'bg-red-100 text-red-700';
  };

  return (
    <div className="p-8">
      <h2 className="text-2xl font-bold text-slate-800 mb-2">
        Classroom Information Management
      </h2>

      <p className="text-sm text-slate-500 mb-6">
        View classroom details, seating capacity and room availability.
      </p>

      {loading && (
        <p className="text-slate-500">Loading classrooms...</p>
      )}

      {error && (
        <div className="mb-4 rounded-lg bg-red-50 p-4 text-red-600">
          {error}
        </div>
      )}

      {!loading && !error && classrooms.length === 0 && (
        <div className="rounded-xl bg-white p-6 text-slate-500 shadow-sm">
          No classrooms have been registered yet.
        </div>
      )}

      {!loading && classrooms.length > 0 && (
        <div className="overflow-x-auto rounded-xl border border-slate-200 bg-white shadow-sm">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-50 text-slate-600">
              <tr>
                <th className="p-4">Room Number</th>
                <th className="p-4">Building</th>
                <th className="p-4">Room Type</th>
                <th className="p-4">Capacity</th>
                <th className="p-4">Status</th>
              </tr>
            </thead>

            <tbody>
              {classrooms.map((room) => (
                <tr
                  key={room.id}
                  className="border-t border-slate-100 hover:bg-slate-50"
                >
                  <td className="p-4 font-semibold text-slate-800">
                    {room.room_number}
                  </td>

                  <td className="p-4">
                    {room.building || 'Not specified'}
                  </td>

                  <td className="p-4">
                    {room.room_type}
                  </td>

                  <td className="p-4">
                    {room.capacity}
                  </td>

                  <td className="p-4">
                    <span
                      className={`rounded-full px-3 py-1 text-xs font-semibold ${statusStyle(room.status)}`}
                    >
                      {room.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
