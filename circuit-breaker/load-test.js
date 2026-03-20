import http from 'k6/http';

export const options = {
  stages: [
    { duration: '30s', target: 1 },
  ]
};

export default function () {
  const response = http.get('http://localhost:80/probe');
}