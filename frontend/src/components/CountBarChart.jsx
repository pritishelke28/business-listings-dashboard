import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts'

const COLORS = ['#e8a04c', '#5fb3a3', '#d9705f']

export default function CountBarChart({ data, color = COLORS[0], height = 260 }) {
  if (!data || data.length === 0) return null

  return (
    <ResponsiveContainer width="100%" height={height}>
      <BarChart data={data} layout="vertical" margin={{ left: 10, right: 20, top: 4, bottom: 4 }}>
        <CartesianGrid stroke="#2c3444" horizontal={false} />
        <XAxis type="number" tick={{ fill: '#a7ada3', fontSize: 11, fontFamily: 'IBM Plex Mono' }} axisLine={{ stroke: '#2c3444' }} tickLine={false} />
        <YAxis
          type="category"
          dataKey="label"
          width={110}
          tick={{ fill: '#eef0e9', fontSize: 12, fontFamily: 'IBM Plex Mono' }}
          axisLine={{ stroke: '#2c3444' }}
          tickLine={false}
        />
        <Tooltip
          cursor={{ fill: 'rgba(255,255,255,0.03)' }}
          contentStyle={{ background: '#212836', border: '1px solid #2c3444', fontFamily: 'IBM Plex Mono', fontSize: 12 }}
          labelStyle={{ color: '#eef0e9' }}
        />
        <Bar dataKey="count" fill={color} radius={[0, 2, 2, 0]} barSize={14} />
      </BarChart>
    </ResponsiveContainer>
  )
}
