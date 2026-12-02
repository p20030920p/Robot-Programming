// Copyright (c) 2026 p20030920p and zfyyyyy
// SPDX-License-Identifier: MIT

#ifndef ALGO_CORE__GRAPH__ASTAR_HPP_
#define ALGO_CORE__GRAPH__ASTAR_HPP_

#include <string>

#include "algo_core/grid_planner.hpp"

namespace algo_core
{

class AStarPlanner final : public GridPlanner
{
public:
  std::string name() const override {return "astar";}

  PlanResult plan(const CostGrid & grid, const Pose2D & start, const Pose2D & goal) override;
};

}  // namespace algo_core

#endif  // ALGO_CORE__GRAPH__ASTAR_HPP_
