
data {
  int<lower=0> n;
  vector[n] x;
  vector[n] y;
}

parameters {
  real alpha;
  real beta;
  real<lower=0> sigma;
}

model {
  // Priors
  alpha ~ normal(0, 10);
  beta ~ normal(0, 10);
  sigma ~ cauchy(0, 5);
  
  // Likelihood
  y ~ normal(alpha + beta * x, sigma);
}

generated quantities {
  vector[n] y_rep;
  real y_mean_rep;
  
  for (i in 1:n) {
    y_rep[i] = normal_rng(alpha + beta * x[i], sigma);
  }
  y_mean_rep = normal_rng(alpha + beta * mean(x), sigma);
}

