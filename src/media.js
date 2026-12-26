// Only these originals may enter the build. Captions double as gallery labels.
export const rides = [
  ['cycling-hero-bike-and-sky', 'A sky worth stopping for', 'A cyclist looking down at his bike beneath a vast, cloud-filled sky'],
  ['cycling-lakeside-portrait', 'Along the lakeshore', 'Mounir standing beside a road bike on the shore'],
  ['cycling-niagara-falls-portrait', 'A ride to Niagara Falls', 'Mounir in a cycling helmet beside the falls'],
  ['cycling-open-road-with-friend', 'Out on the open road', 'Two riders paused beside a long, open road'],
  ['cycling-niagara-waterfront', 'The Niagara waterfront', 'A cyclist beside the rapids with a skyline in the distance'],
  ['cycling-friends-bridge', 'A pause on the bridge', 'Two friends leaning on a bridge railing above the river'],
  ['cycling-group-three-riders', 'Riding together', 'Three cyclists with their bicycles on a sunny street'],
  ['cycling-beach-break', 'A break on the beach', 'Two riders resting on the sand between their bikes'],
  ['cycling-friends-city-portrait', 'Back in the city', 'Two cyclists standing with their bikes in front of a city building']
]
export const celebration = [
  ['community-celebration-gathering', 'Syrian community celebration · December 2026', 'Guests gathered around tables decorated with Syrian flags'],
  ['community-celebration-unity', 'Standing together', 'People standing together throughout the hall, facing the stage'],
  ['community-celebration-stage', 'A moment on stage', 'A speaker addressing the gathering from the front of the hall']
]
export const professional = 'portrait-professional'
export const personal = 'portrait-personal'
export const leadership = 'leadership-shared-journey'
export const oil = 'oilfield-engineering-historical-photo'
export const leaves = 'meditation-nature-bodhi-tree-leaves'
export const clip = 'oilfield-engineering-archive-clip.mp4'
export const sources = {
  [professional]: 'portraits/portrait-professional.webp',
  [personal]: 'portraits/portrait-personal.webp',
  [leadership]: 'portfolio/leadership-shared-journey.webp',
  [oil]: 'oilfield-engineering/oilfield-engineering-historical-photo.webp',
  [leaves]: 'meditation/meditation-nature-bodhi-tree-leaves.png',
  ...Object.fromEntries(celebration.map(([key]) => [key, `community/${key}.webp`])),
  ...Object.fromEntries(rides.map(([key], index) => [key, `cycling/0${index + 1} - ${key}.jpg`]))
}
