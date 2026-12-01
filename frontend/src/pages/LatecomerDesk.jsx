
import React, { useEffect, useState } from 'react';
import client from '../api/client';

export default function LatecomerDesk() {
  const [records, setRecords] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const fetchRecords = async () => {
    try {
      setError('');
      const res = await client.get('/latecomers/active');
      setRecords(res.data);
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        'Unable to load latecomer records. Check your access permissions.'
      );
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchRecords();
  }, []);

  const collectCard = async (id) => {
    try {
      await client.post(`/latecomers/${id}/collect-id`);
      await fetchRecords();
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to collect ID card.');
    }
  };

  const returnCard = async (id) => {
    try {
      await client.post(`/latecomers/${id}/return-id`);
      await fetchRecords();
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to return ID card.');
    }
  };

  return (
    <div className="p-8">
      <h2 className="text-2xl font-bold text-slate-800 mb-2">
        Latecomer Management
      </h2>

      <p className="text-sm text-slate-500 mb-6">
        Security Gate Checkpoint and Student ID Card Tracking
      </p>

      {error && (
        <div className="mb-4 rounded-lg bg-red-50 p-4 text-red-600">
          {error}
        </div>
      )}

      {loading ? (
        <p className="text-slate-500">Loading latecomer records...</p>
      ) : (
        <div className="overflow-x-auto rounded-2xl border border-slate-200 bg-white shadow-sm">
          <table className="w-full text-left text-sm">
            <thead className="border-b border-slate-200 bg-slate-50 text-slate-600">
              <tr>
                <th className="p-4">Record ID</th>
                <th className="p-4">Student ID</th>
                <th className="p-4">Arrival Time</th>
                <th className="p-4">Minutes Late</th>
                <th className="p-4">ID Card Status</th>
                <th className="p-4 text-right">Actions</th>
              </tr>
            </thead>

            <tbody>
              {records.map((record) => (
                <tr
                  key={record.id}
                  className="border-b border-slate-100 hover:bg-slate-50"
                >
                  <td className="p-4">{record.id}</td>

                  <td className="p-4 font-semibold">
                    Student #{record.student_id}
                  </td>

                  <td className="p-4">
                    {record.arrival_time
                      ? new Date(record.arrival_time).toLocaleString()
                      : 'Not available'}
                  </td>

                  <td className="p-4 font-semibold text-rose-600">
                    +{record.delay_minutes} mins
                  </td>

                  <td className="p-4">
                    {record.id_card_returned ? (
                      <span className="rounded-full bg-emerald-100 px-3 py-1 text-xs text-emerald-700">
                        Returned
                      </span>
                    ) : record.id_card_collected ? (
                      <span className="rounded-full bg-amber-100 px-3 py-1 text-xs text-amber-700">
                        Held at Security Gate
                      </span>
                    ) : (
                      <span className="rounded-full bg-slate-100 px-3 py-1 text-xs text-slate-700">
                        Pending Collection
                      </span>
                    )}
                  </td>

                  <td className="p-4 text-right">
                    {!record.id_card_collected ? (
                      <button
                        onClick={() => collectCard(record.id)}
                        className="rounded-lg bg-amber-600 px-3 py-2 text-xs font-semibold text-white hover:bg-amber-700"
                      >
                        Collect ID Card
                      </button>
                    ) : !record.id_card_returned ? (
                      <button
                        onClick={() => returnCard(record.id)}
                        className="rounded-lg bg-emerald-600 px-3 py-2 text-xs font-semibold text-white hover:bg-emerald-700"
                      >
                        Return ID Card
                      </button>
                    ) : (
                      <span className="text-xs text-slate-400">
                        Transaction Complete
                      </span>
                    )}
                  </td>
                </tr>
              ))}

              {records.length === 0 && (
                <tr>
                  <td colSpan="6" className="p-8 text-center text-slate-500">
                    No active latecomer records found.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
