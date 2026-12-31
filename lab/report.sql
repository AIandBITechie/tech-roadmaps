SELECT v.venue,
       COUNT(DISTINCT s.order_id) AS orders,
       COUNT(DISTINCT s.buyer) AS buyers,
       COALESCE(SUM(s.cents), 0) AS paid_cents
FROM venues AS v
LEFT JOIN sales AS s ON s.venue = v.venue AND s.status = 'Paid'
GROUP BY v.venue
ORDER BY v.venue;
