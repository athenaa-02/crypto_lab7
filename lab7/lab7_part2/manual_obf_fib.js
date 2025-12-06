function x1(x2) {
  if (x2 < 0) {
    throw new Error("bad");
  }
  let x3 = 0,
    x4 = 1;
  for (let x5 = 0; x5 < x2; x5++) {
    [x3, x4] = [x4, x3 + x4];
  }
  return x3;
}

for (let x6 = 0; x6 < 10; x6++) {
  console.log(x6, x1(x6));
}
