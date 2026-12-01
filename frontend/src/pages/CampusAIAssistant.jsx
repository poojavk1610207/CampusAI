
import React, { useState } from 'react';
import client from '../api/client';
import { Send, Bot, User } from 'lucide-react';

export default function CampusAIAssistant() {
  const [question, setQuestion] = useState('');
  const [chat, setChat] = useState([]);
  const [loading, setLoading] = useState(false);

  const askAgent = async (e) => {
    e.preventDefault();

    if (!question.trim() || loading) return;

    const userQuery = question.trim();

    setQuestion('');
    setChat((prev) => [
      ...prev,
      { sender: 'user', text: userQuery }
    ]);

    setLoading(true);

    try {
      const res = await client.post(
        `/ai/ask?question=${encodeURIComponent(userQuery)}`
      );

      const answer =
        res.data.answer ||
        res.data.response ||
        'The AI assistant returned no answer.';

      setChat((prev) => [
        ...prev,
        { sender: 'bot', text: answer }
      ]);
    } catch (err) {
      const message =
        err.response?.data?.detail ||
        'Unable to connect to the CampusAI assistant. Please check the backend.';

      setChat((prev) => [
        ...prev,
        { sender: 'bot', text: message }
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="mx-auto flex h-[calc(100vh-4rem)] max-w-4xl flex-col justify-between p-8">
      <div>
        <h2 className="mb-1 text-2xl font-bold text-slate-800">
          CampusAI Assistant
        </h2>

        <p className="mb-6 text-sm text-slate-500">
          Ask questions about classrooms, attendance and latecomer records.
        </p>
      </div>

      <div className="mb-4 flex-1 space-y-4 overflow-y-auto rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        {chat.length === 0 && (
          <div className="flex h-full flex-col items-center justify-center text-center text-slate-400">
            <Bot className="mb-3 h-12 w-12 text-indigo-400" />

            <p className="font-semibold text-slate-600">
              How can I assist you today?
            </p>

            <p className="mt-2 text-xs">
              Try asking: "How many classrooms are available?"
            </p>
          </div>
        )}

        {chat.map((msg, index) => (
          <div
            key={index}
            className={`flex items-start gap-3 ${
              msg.sender === 'user' ? 'justify-end' : ''
            }`}
          >
            {msg.sender === 'bot' && (
              <div className="rounded-xl bg-indigo-100 p-2 text-indigo-600">
                <Bot className="h-5 w-5" />
              </div>
            )}

            <div
              className={`max-w-lg rounded-2xl p-3.5 text-sm leading-relaxed ${
                msg.sender === 'user'
                  ? 'rounded-tr-none bg-indigo-600 text-white'
                  : 'rounded-tl-none bg-slate-100 text-slate-800'
              }`}
            >
              {msg.text}
            </div>

            {msg.sender === 'user' && (
              <div className="rounded-xl bg-slate-200 p-2 text-slate-600">
                <User className="h-5 w-5" />
              </div>
            )}
          </div>
        ))}

        {loading && (
          <p className="text-xs italic text-slate-400">
            CampusAI Agent is analyzing your question...
          </p>
        )}
      </div>

      <form onSubmit={askAgent} className="flex gap-2">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask CampusAI something..."
          className="flex-1 rounded-xl border border-slate-200 p-3 text-sm outline-none focus:ring-2 focus:ring-indigo-500"
        />

        <button
          type="submit"
          disabled={loading || !question.trim()}
          className="rounded-xl bg-indigo-600 p-3 text-white shadow-md transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-50"
        >
          <Send className="h-5 w-5" />
        </button>
      </form>
    </div>
  );
}
